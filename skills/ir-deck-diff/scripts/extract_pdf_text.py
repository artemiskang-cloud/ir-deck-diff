# -*- coding: utf-8 -*-
"""inputs/*.pdf 의 전문 텍스트를 쪽 구분자와 함께 추출한다.

사용:
    PYTHONUTF8=1 py <스킬>/scripts/extract_pdf_text.py [입력디렉터리] [출력디렉터리]

기본값:
    입력 = ./inputs
    출력 = ./.ir_work

주의:
    Python 에는 항상 OS 네이티브 경로를 넘긴다.
    Git Bash 스타일 "/c/temp/..." 를 넘기면 Windows 에서 "C:\\c\\temp\\..." 에 만들어진다.
"""
import glob
import os
import sys

try:
    import pdfplumber
except ImportError:
    sys.exit("pdfplumber 없음 →  py -m pip install pdfplumber")

SECTION_HINTS = [
    "RECENT NOTABLE", "Product Developments", "Pipeline Developments",
    "Corporate Developments", "Pipeline Progress", "Catalysts", "Glossary",
    "FINANCIAL GUIDANCE", "REVENUES",
]


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.getcwd(), "inputs")
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.getcwd(), ".ir_work")

    pdfs = sorted(glob.glob(os.path.join(in_dir, "*.pdf")))
    if not pdfs:
        sys.exit(f"[!] PDF 없음: {in_dir}")

    os.makedirs(out_dir, exist_ok=True)
    written = []

    for path in pdfs:
        name = os.path.splitext(os.path.basename(path))[0]
        parts = []
        with pdfplumber.open(path) as pdf:
            n = len(pdf.pages)
            for i, page in enumerate(pdf.pages, 1):
                parts.append(f"\n\n########## PAGE {i} ##########\n")
                parts.append(page.extract_text() or "")
        text = "".join(parts)

        out = os.path.join(out_dir, name[:60].replace(" ", "_") + ".txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        written.append((out, text))
        print(f"{n:3d}쪽  {len(text):8,d}자  {out}")

    # 섹션 지도 자동 출력
    print("\n=== 섹션 지도 ===")
    for out, text in written:
        hits = []
        page = 0
        for line in text.splitlines():
            if line.startswith("########## PAGE "):
                page = int(line.split()[2])
            elif len(line.strip()) < 90 and any(
                    (h in line) if h.isupper() else (h.lower() in line.lower())
                    for h in SECTION_HINTS):
                hits.append((page, line.strip()[:70]))
        if hits:
            print(f"\n{os.path.basename(out)}")
            for page, line in hits[:25]:
                print(f"  p.{page:<3} {line}")

    print(f"\n완료 — {len(pdfs)}개 파일 → {out_dir}")
    print("다음: 차트덱에서 ① 공식 diff 표 ② 카탈리스트 ③ 글로서리 를 찾을 것")


if __name__ == "__main__":
    main()
