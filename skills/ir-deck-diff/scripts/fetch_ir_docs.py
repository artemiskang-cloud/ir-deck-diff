# -*- coding: utf-8 -*-
"""IR 원문(릴리스 · 차트덱)을 IR 사이트에서 찾아 inputs/ 로 내려받는다.

STEP 1 하드 게이트를 자동으로 통과시키기 위한 도구다.
차트덱을 못 구하면 단계 이동을 구조적으로 놓치므로, 사용자에게 요청하기 전에 먼저 시도한다.

사용:
    # 등록된 회사의 문서 목록 보기 (다운로드 안 함)
    PYTHONUTF8=1 py fetch_ir_docs.py --list lilly

    # IR 페이지에서 PDF/프레젠테이션 링크 찾기 (핵심 기능)
    PYTHONUTF8=1 py fetch_ir_docs.py --discover https://investor.lilly.com/webcasts-and-presentations
    PYTHONUTF8=1 py fetch_ir_docs.py --discover <URL> --filter Presentation

    # 내려받기
    PYTHONUTF8=1 py fetch_ir_docs.py --get <URL> --as LLY-Q3-2025-Earnings-Presentation.pdf

    # HTML 릴리스를 평문으로 변환 (.ir_work/ 에 저장)
    PYTHONUTF8=1 py fetch_ir_docs.py --totext inputs/LLY-Q3-2025-Earnings-Release.html

왜 --discover 가 필요한가:
    Lilly 차트덱은 investor.lilly.com/static-files/<uuid> 에 있고 UUID 는 추측할 수 없다.
    검색이나 경로 추측은 실패율이 높다. IR 페이지 HTML 의 <a> 텍스트-URL 쌍을 파싱하는 것이
    가장 확실하다. 회사별 IR 페이지 주소는 references/company-profiles.md 참조.

주의:
    - SEC 는 User-Agent 에 연락 가능한 이메일을 요구한다. IR_UA 환경변수로 지정할 수 있다.
    - 다운로드 실패 시 0바이트 파일이 남으면 extract_pdf_text.py 가 통째로 죽는다.
      이 스크립트는 0바이트/비-PDF 를 자동으로 지운다.
"""
import os
import re
import sys
import html as htmllib
import urllib.parse
import subprocess
from pathlib import Path

DEFAULT_UA = os.environ.get(
    "IR_UA",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
)

# 회사별 IR 페이지 — 여기서 --discover 를 돌린다.
# 상세(덱 구조 · URL 패턴)는 references/company-profiles.md
REGISTRY = {
    "lilly": {
        "name": "Eli Lilly",
        "ticker": "LLY",
        "ir": "https://investor.lilly.com/webcasts-and-presentations",
        "note": "제목이 'Q{n} {연도} Lilly Presentation' / '... Press Release' 형식. "
                "경로는 /static-files/<uuid> 라 추측 불가 — 반드시 --discover 로 찾는다.",
    },
    "merck": {
        "name": "Merck",
        "ticker": "MRK",
        "ir": "https://www.merck.com/investor-relations/events-and-presentations/",
        "note": "차트덱 경로 규칙: /wp-content/uploads/sites/124/{연도}/{발표월}/"
                "{분기}-Merck-Earnings-Presentation.pdf (예: 2025/07/2Q25-...). "
                "릴리스는 SEC EDGAR EX-99.1 이 안정적.",
    },
    "pfizer": {
        "name": "Pfizer",
        "ticker": "PFE",
        "ir": "https://insights.pfizer.com/quarterly-earnings/",
        "note": "Q4CDN 직접 경로: https://s206.q4cdn.com/795948973/files/doc_financials/"
                "{연도}/q{n}/... (Earnings-Release-FINAL.pdf / Earnings-Charts-FINAL.pdf)",
    },
}

DOC_RE = re.compile(r"\.(pdf|htm|html)(\?|$)", re.I)
LINK_RE = re.compile(r'<a[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', re.S | re.I)


def fetch(url, out=None, binary=True):
    """curl 로 받는다. 실패 시 None."""
    cmd = ["curl", "-sSL", "-A", DEFAULT_UA, "-m", "120"]
    if out:
        cmd += ["-o", str(out)]
    cmd.append(url)
    try:
        r = subprocess.run(cmd, capture_output=not out, timeout=180)
    except (subprocess.TimeoutExpired, FileNotFoundError) as e:
        print(f"[!] {e}")
        return None
    if r.returncode != 0:
        print(f"[!] curl 실패 (exit {r.returncode}): {url}")
        return None
    return out if out else (r.stdout if binary else r.stdout.decode("utf-8", "replace"))


def cmd_list(key):
    key = key.lower()
    if key not in REGISTRY:
        print(f"등록된 회사: {', '.join(REGISTRY)}")
        return
    p = REGISTRY[key]
    print(f"{p['name']} ({p['ticker']})")
    print(f"  IR 페이지 : {p['ir']}")
    print(f"  메모      : {p['note']}")
    print(f"\n다음: PYTHONUTF8=1 py fetch_ir_docs.py --discover {p['ir']} --filter Presentation")


def cmd_discover(url, keyword=None):
    """IR 페이지 HTML 에서 문서 링크의 (제목, URL) 쌍을 뽑는다."""
    raw = fetch(url, binary=False)
    if raw is None:
        return
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", "replace")

    base = urllib.parse.urlparse(url)
    seen, rows = set(), []
    for m in LINK_RE.finditer(raw):
        href = htmllib.unescape(m.group(1)).strip()
        text = htmllib.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            continue
        # 문서로 보이는 링크만: 확장자가 있거나 static-files 류
        if not (DOC_RE.search(href) or "static-file" in href or "/files/" in href):
            continue
        if keyword and keyword.lower() not in text.lower():
            continue
        full = urllib.parse.urljoin(f"{base.scheme}://{base.netloc}", href)
        if full in seen:
            continue
        seen.add(full)
        rows.append((text, full))

    if not rows:
        print("  (문서 링크 없음)")
        print("  → JS 렌더링 페이지일 수 있다. 다른 IR 하위 페이지를 시도하거나")
        print("    references/company-profiles.md 의 직접 경로 규칙을 쓸 것.")
        return

    print(f"--- 문서 링크 {len(rows)}건 ---")
    for text, full in rows:
        print(f"  {text[:52]:54s} {full}")
    print("\n다음: --get <URL> --as <파일명> 으로 inputs/ 에 내려받는다.")
    print("      차트덱 파일명 규칙: <티커>-Q<분기>-<연도>-Earnings-Presentation.pdf")


def cmd_get(url, name):
    Path("inputs").mkdir(exist_ok=True)
    out = Path("inputs") / name
    fetch(url, out=out)
    if not out.exists():
        print(f"[!] 저장 실패: {out}")
        return
    size = out.stat().st_size
    head = out.open("rb").read(8)
    if size < 1024:
        out.unlink()
        print(f"[!] {size}바이트 — 실패로 보고 삭제했다 (0바이트 PDF 는 추출을 통째로 죽인다)")
        return
    if name.lower().endswith(".pdf") and not head.startswith(b"%PDF"):
        out.unlink()
        print(f"[!] PDF 가 아니다 (선두 {head!r}) — 삭제했다. HTML 오류 페이지일 수 있다")
        return
    print(f"저장 완료: {out}  ({size:,} bytes)")
    print("\n다음: Sources 시트의 '로컬 사본' 열과 '검증 상태' 를 갱신할 것.")


def cmd_totext(path):
    """HTML 릴리스를 평문으로. PDF 는 extract_pdf_text.py 를 쓴다."""
    src = Path(path)
    if not src.exists():
        sys.exit(f"[!] 없음: {src}")
    s = src.read_text(encoding="utf-8", errors="replace")
    s = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", s)
    s = re.sub(r"(?is)<br\s*/?>|</(p|div|tr|li|h[1-6]|td)>", "\n", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = htmllib.unescape(s)
    s = re.sub(r"[ \t\xa0]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    outdir = Path(".ir_work")
    outdir.mkdir(exist_ok=True)
    out = outdir / (src.stem + ".txt")
    out.write_text(s, encoding="utf-8")
    print(f"{out}  ({len(s):,}자)")
    print("\n다음: 섹션 지도를 만든다 —")
    print(f'  grep -n "Regulatory\\|Clinical\\|Pipeline\\|Highlights\\|Developments" {out}')


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--list":
        cmd_list(a[1] if len(a) > 1 else "")
    elif a[0] == "--discover":
        kw = None
        if "--filter" in a:
            kw = a[a.index("--filter") + 1]
        cmd_discover(a[1], kw)
    elif a[0] == "--get":
        if "--as" not in a:
            sys.exit("[!] --as <파일명> 이 필요하다")
        cmd_get(a[1], a[a.index("--as") + 1])
    elif a[0] == "--totext":
        cmd_totext(a[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
