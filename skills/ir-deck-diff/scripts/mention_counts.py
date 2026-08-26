# -*- coding: utf-8 -*-
"""자산별 등장 횟수를 문서별로 교차 집계한다 — 누락 후보 탐지용.

한 문서에만 등장하는 자산이 곧 누락 후보다.
실측: sasanlimab  릴리스 0회 / 차트덱 3회  →  허가신청 단계 진입을 통째로 놓쳤었다.

사용:
    PYTHONUTF8=1 py mention_counts.py 자산1 자산2 ...
    PYTHONUTF8=1 py mention_counts.py --auto            # 자동 후보 추출
    PYTHONUTF8=1 py mention_counts.py --dir .ir_work 자산1 ...

기본 입력: ./.ir_work/*.txt  (extract_pdf_text.py 산출물)
"""
import glob
import os
import re
import sys
from collections import Counter

# 자동 모드에서 자산명 후보로 볼 패턴
CODE_RE = re.compile(r"\b(?:PF|MK|BMS|AZD|GSK|LY|SSGJ|HRS|ARV)[- ]?\d{3,8}\b", re.I)
NAME_RE = re.compile(r"\b[a-z]{4,}(?:mab|nib|tide|cept|gene|parib|vedotin|zumab|limab|ciclib|gliflozin|sertib)\b", re.I)
STOP = {"the", "and", "for", "with", "that", "this", "from", "were", "have"}


def load(dirpath):
    docs = {}
    for p in sorted(glob.glob(os.path.join(dirpath, "*.txt"))):
        with open(p, encoding="utf-8") as f:
            docs[os.path.basename(p)] = f.read()
    return docs


def short(name, width=30):
    n = name.replace(".txt", "")
    return n if len(n) <= width else n[:width - 1] + "…"


def main():
    args = sys.argv[1:]
    dirpath = os.path.join(os.getcwd(), ".ir_work")
    if "--dir" in args:
        i = args.index("--dir")
        dirpath = args[i + 1]
        del args[i:i + 2]

    auto = "--auto" in args
    if auto:
        args.remove("--auto")

    docs = load(dirpath)
    if not docs:
        sys.exit(f"[!] 텍스트 없음: {dirpath}  (먼저 extract_pdf_text.py 실행)")

    if auto:
        c = Counter()
        for text in docs.values():
            for m in CODE_RE.findall(text) + NAME_RE.findall(text):
                t = m.strip().lower()
                if t not in STOP:
                    c[t] += 1
        terms = [t for t, _ in c.most_common(40)]
        print(f"[자동 모드] 후보 {len(terms)}개 추출 — 결과를 보고 실제 자산명으로 다시 돌릴 것\n")
    else:
        terms = args
    if not terms:
        sys.exit(__doc__)

    names = list(docs)
    table = {t: [len(re.findall(re.escape(t), docs[n], re.I)) for n in names] for t in terms}

    # 포괄 문서 판별: 질의 자산의 30% 이상을 언급하는 문서만 누락 판정에 쓴다.
    # 단일 주제 프레스릴리스는 대부분의 자산을 안 다루므로 판정에서 제외한다.
    COVERAGE = 0.30
    broad = [i for i in range(len(names))
             if sum(1 for t in terms if table[t][i] > 0) >= max(1, len(terms) * COVERAGE)]
    narrow = [i for i in range(len(names)) if i not in broad]

    w = max(len(t) for t in terms) + 2
    print(f"{'자산':<{w}}" + "".join(f"{short(n, 26):>28}" for n in names) + "   판정")
    print("-" * (w + 28 * len(names) + 12))

    flagged = []
    for t in terms:
        counts = table[t]
        zeros = [names[i] for i in broad if counts[i] == 0]
        hits = [i for i in broad if counts[i] > 0]
        mark = ""
        if hits and zeros:
            mark = "  <- 누락 후보"
            flagged.append((t, zeros))
        print(f"{t:<{w}}" + "".join(f"{c:>28}" for c in counts) + mark)

    if narrow:
        print("\n[판정 제외] 단일 주제 문서로 판단 (질의 자산 커버리지 30% 미만):")
        for i in narrow:
            print(f"  - {names[i]}")

    if flagged:
        print("\n=== 누락 후보 ===")
        for t, zeros in flagged:
            print(f"  {t} — 다음 문서에 미등장: {', '.join(short(z, 40) for z in zeros)}")
        print("\n한 문서에만 있는 자산은 그 문서를 빠뜨리면 구조적으로 못 잡는다. 전부 확인할 것.")
    else:
        print("\n모든 자산이 전 문서에 등장 — 문서 간 커버리지 편차 없음.")


if __name__ == "__main__":
    main()
