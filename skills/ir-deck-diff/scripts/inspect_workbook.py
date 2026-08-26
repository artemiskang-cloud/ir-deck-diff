# -*- coding: utf-8 -*-
"""정답지 엑셀의 구조와 내용을 덤프한다 — 채점 전 현황 파악용.

사용:
    PYTHONUTF8=1 py inspect_workbook.py <xlsx>                # 구조 + 요약
    PYTHONUTF8=1 py inspect_workbook.py <xlsx> --full         # 전체 셀 덤프
    PYTHONUTF8=1 py inspect_workbook.py <xlsx> --sheet Diff_정답지
    PYTHONUTF8=1 py inspect_workbook.py <xlsx> --company Pfizer
"""
import sys
from collections import Counter

try:
    import openpyxl
except ImportError:
    sys.exit("openpyxl 없음 →  py -m pip install openpyxl")

JUDGE_VOCAB = {"중단", "진전", "신규", "혼재", "관찰", "무변화"}


def cell(v, width=44):
    if v is None:
        return ""
    s = str(v).replace("\n", " ")
    return s if len(s) <= width else s[:width - 1] + "…"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    args = sys.argv[2:]
    full = "--full" in args
    sheet = args[args.index("--sheet") + 1] if "--sheet" in args else None
    company = args[args.index("--company") + 1] if "--company" in args else None

    wb = openpyxl.load_workbook(path, data_only=True)
    print(f"파일: {path}")
    print(f"시트: {wb.sheetnames}\n")

    for ws in wb.worksheets:
        if sheet and ws.title != sheet:
            continue
        print(f"===== {ws.title}  ({ws.max_row - 1} rows x {ws.max_column} cols) =====")
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            print("  (비어 있음)\n")
            continue
        header = rows[0]
        print("  열: " + " | ".join(str(h) for h in header if h is not None))

        body = [r for r in rows[1:] if any(c is not None for c in r)]
        if company:
            body = [r for r in body if r and str(r[0]) == company]

        # 판정 분포 + 어휘 위반 검사
        if "변화 판정" in [str(h) for h in header]:
            j = [str(h) for h in header].index("변화 판정")
            dist = Counter(r[j] for r in body if r[j] is not None)
            print("\n  판정 분포:")
            for k, v in dist.most_common():
                bad = "" if k in JUDGE_VOCAB else "   ← 어휘 위반 (6개 중 하나여야 함)"
                print(f"    {k}: {v}{bad}")

        # 검증 상태 분포
        hdrs = [str(h) for h in header]
        if "검증 상태" in hdrs:
            j = hdrs.index("검증 상태")
            dist = Counter(str(r[j]).split(" (")[0] for r in body if r[j] is not None)
            print("\n  검증 상태:")
            for k, v in dist.most_common():
                print(f"    {k}: {v}")

        if full or sheet or company:
            print()
            for i, r in enumerate(body, 1):
                print(f"  [{i:02d}] " + " | ".join(cell(c) for c in r))
        print()

    print("다음: 원문에서 추출한 이벤트 목록과 1:1 대조하여 정확/부분/누락 채점")


if __name__ == "__main__":
    main()
