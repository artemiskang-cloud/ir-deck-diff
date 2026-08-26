# -*- coding: utf-8 -*-
"""PDF 한 페이지의 단어 x좌표를 출력해 표의 열 귀속을 검증한다.

pdfplumber 의 extract_text() 는 다단 표의 열을 뒤섞는다.
표에서 읽은 사실(자산이 어느 단계 열에 있는가 등)은 반드시 이 스크립트로 확인한다.

사용:
    # 페이지 전체를 행으로 묶어 x좌표와 함께
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지>

    # 특정 단어만 추적 (열 귀속 확인)
    PYTHONUTF8=1 py verify_table_columns.py <pdf> <페이지> SSGJ-707 Sasanlimab Advanced

읽는 법:
    헤더 단어의 x0 로 열 경계를 잡고, 본문 단어의 x0 가 어느 헤더에 가장 가까운지 본다.
        Advanced to Phase 2 → x0≈175 | Phase 3 → x0≈368 | Registration → x0≈562
        SSGJ-707 x0=173  →  Phase 2 열   (Phase 3 아님)
"""
import sys

try:
    import pdfplumber
except ImportError:
    sys.exit("pdfplumber 없음 →  py -m pip install pdfplumber")

ROW_TOL = 6.0  # 같은 행으로 묶을 y 허용 오차(pt)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)

    path, pageno = sys.argv[1], int(sys.argv[2])
    targets = [t.lower() for t in sys.argv[3:]]

    with pdfplumber.open(path) as pdf:
        if not 1 <= pageno <= len(pdf.pages):
            sys.exit(f"[!] 페이지 범위 초과: 1–{len(pdf.pages)}")
        page = pdf.pages[pageno - 1]
        words = page.extract_words()
        width, height = page.width, page.height

    print(f"파일   : {path}")
    print(f"페이지 : {pageno} / 크기 {width:.0f} x {height:.0f} pt / 단어 {len(words)}개\n")

    if targets:
        print("--- 추적 단어 (x0 오름차순) ---")
        hits = [w for w in words if any(t in w["text"].lower() for t in targets)]
        if not hits:
            print("  (일치 없음)")
            return
        for w in sorted(hits, key=lambda w: (w["top"], w["x0"])):
            print(f'  {w["text"]!r:30} x0={w["x0"]:7.1f}  top={w["top"]:7.1f}')
        print("\n힌트: 헤더 단어들의 x0 를 열 경계로 삼아 본문 단어의 소속 열을 판정할 것.")
        return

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


if __name__ == "__main__":
    main()
