# -*- coding: utf-8 -*-
"""PDF 한 페이지의 단어 x좌표와 색상을 출력해 표의 열 귀속 · 변경 표시를 검증한다.

pdfplumber 의 extract_text() 는 다단 표의 열을 뒤섞고, 색상 정보는 통째로 버린다.
표에서 읽은 사실(자산이 어느 단계 열에 있는가, 이번 분기에 바뀐 항목인가)은
반드시 이 스크립트로 확인한다.

사용:
    # 페이지 전체를 행으로 묶어 x좌표와 함께
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지>

    # 특정 단어만 추적 (열 귀속 확인)
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지> SSGJ-707 Sasanlimab

    # 색상 분포 — 변경 표시 · 긍정/부정 마커 판별
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지> --colors

    # 특정 색상 단어만 (예: 검정 = 변경 항목)
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지> --color=0.0

읽는 법:
    [열 귀속] 헤더 단어의 x0 로 열 경계를 잡고, 본문 단어의 x0 가 어느 헤더에 가까운지 본다.
        Advanced to Phase 2 → x0≈175 | Phase 3 → x0≈368 | Registration → x0≈562
        SSGJ-707 x0=173  →  Phase 2 열   (Phase 3 아님)

    [변경 표시] 같은 표 안에서 색이 갈리면 그게 회사가 찍은 diff 신호다.
        Lilly 차트덱 p.16 기준
          (0.0,)                    검정 = 변경 (ADDITION / REMOVAL / ACHIEVED)
          (0.129,)                  회색 = 미변경
          (0.0, 0.349, 0.62)        청색 = 달성 — 긍정   (p.17 ✓+)
          (0.659, 0.11, 0.0784)     적색 = 달성 — 부정   (p.17 ✓-)  ★ 놓치기 쉬움

    회사마다 색 값이 다르다. --colors 로 분포를 먼저 보고 의미를 확정할 것.
"""
import sys
from collections import Counter, defaultdict

try:
    import pdfplumber
except ImportError:
    sys.exit("pdfplumber 없음 →  py -m pip install pdfplumber")

ROW_TOL = 6.0  # 같은 행으로 묶을 y 허용 오차(pt)


def cstr(c):
    """색상 튜플을 안정적인 문자열 키로."""
    if c is None:
        return "None"
    try:
        return "(" + ", ".join(f"{float(x):.4g}" for x in c) + ")"
    except TypeError:
        return str(c)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)

    path, pageno = sys.argv[1], int(sys.argv[2])
    rest = sys.argv[3:]

    show_colors = "--colors" in rest
    color_filter = None
    for a in rest:
        if a.startswith("--color="):
            color_filter = a.split("=", 1)[1]
    targets = [t.lower() for t in rest if not t.startswith("--")]

    with pdfplumber.open(path) as pdf:
        if not 1 <= pageno <= len(pdf.pages):
            sys.exit(f"[!] 페이지 범위 초과: 1–{len(pdf.pages)}")
        page = pdf.pages[pageno - 1]
        words = page.extract_words(extra_attrs=["non_stroking_color"])
        width, height = page.width, page.height

    print(f"파일   : {path}")
    print(f"페이지 : {pageno} / 크기 {width:.0f} x {height:.0f} pt / 단어 {len(words)}개\n")

    # ---- 색상 분포 -------------------------------------------------------
    if show_colors:
        cnt = Counter(cstr(w.get("non_stroking_color")) for w in words)
        samples = defaultdict(list)
        for w in words:
            k = cstr(w.get("non_stroking_color"))
            if len(samples[k]) < 10:
                samples[k].append(w["text"])
        print("--- 색상 분포 ---")
        for k, n in cnt.most_common():
            print(f"  {k:28s} {n:4d}개   예: {' '.join(samples[k])[:70]}")
        print("\n힌트: 같은 표에서 색이 갈리면 그게 회사가 찍은 변경 신호다.")
        print("      소수 색상(1~5개)이 긍정/부정 마커인 경우가 많다 — 반드시 확인할 것.")
        return

    # ---- 색상 필터 -------------------------------------------------------
    if color_filter:
        hits = [w for w in words if color_filter in cstr(w.get("non_stroking_color"))]
        print(f"--- 색상 '{color_filter}' 단어 {len(hits)}개 (top, x0 순) ---")
        for w in sorted(hits, key=lambda w: (round(w["top"]), w["x0"])):
            print(f'  {w["text"]!r:30} x0={w["x0"]:7.1f}  top={w["top"]:7.1f}')
        return

    # ---- 단어 추적 -------------------------------------------------------
    if targets:
        print("--- 추적 단어 (top, x0 순) ---")
        hits = [w for w in words if any(t in w["text"].lower() for t in targets)]
        if not hits:
            print("  (일치 없음)")
            return
        for w in sorted(hits, key=lambda w: (w["top"], w["x0"])):
            print(
                f'  {w["text"]!r:28} x0={w["x0"]:7.1f}  top={w["top"]:7.1f}'
                f'  color={cstr(w.get("non_stroking_color"))}'
            )
        print("\n힌트: 헤더 단어들의 x0 를 열 경계로 삼아 본문 단어의 소속 열을 판정할 것.")
        print("      색이 다른 단어는 변경 표시일 수 있다 — --colors 로 분포를 볼 것.")
        return

    # ---- 행별 덤프 -------------------------------------------------------
    rows = []
    for w in sorted(words, key=lambda w: (w["top"], w["x0"])):
        if rows and abs(w["top"] - rows[-1][0]) <= ROW_TOL:
            rows[-1][1].append(w)
        else:
            rows.append([w["top"], [w]])

    print("--- 행별 단어 (top | x0:텍스트) ---")
    for top, ws in rows:
        cells = "  ".join(f'{w["x0"]:.0f}:{w["text"]}' for w in ws)
        print(f"  top={top:7.1f} | {cells}")
    print("\n힌트: --colors 로 변경 표시 색상을 함께 확인할 것.")


if __name__ == "__main__":
    main()
