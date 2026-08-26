# IR 원문 출처 카탈로그

> **에이전트가 읽는 단일 출처는 [`skills/ir-deck-diff/references/company-profiles.md`](../../skills/ir-deck-diff/references/company-profiles.md) 다.**
> 구조·좌표·색상 값을 새로 알아내면 **그 파일에 먼저 쓰고**, 이 문서는 사람이 읽는 해설로 둔다.

**다음 분기에 같은 자료를 다시 받을 때 이 문서부터 본다.**
URL 패턴과 탐색 방법을 남겨 두는 목적이며, 회사별 사이트 구조는 잘 바뀌지 않는다.

> 정답지 `Sources` 시트가 원본이다. 이 문서는 **어떻게 찾았는지**를 기록한다.

---

## 확보 현황 (2026-08-26 기준)

| 회사 | 분기 | 릴리스 | 차트덱 | 프레스릴리스 |
|---|---|:---:|:---:|:---:|
| Pfizer | Q1 2025 | ❌ | — | — |
| Pfizer | Q2 2025 | ✅ 26쪽 | ✅ 28쪽 | ✅ danuglipron 2쪽 |
| Eli Lilly | Q1 2025 | ✅ | ✅ 53쪽 | — |
| Eli Lilly | Q2 2025 | ✅ | ✅ 54쪽 | — |
| Merck | Q1 2025 | ✅ | ❌ | — |
| Merck | Q2 2025 | ✅ | ✅ 33쪽 | — |

**미확보 2건** — Pfizer Q1 릴리스 · Merck Q1 차트덱.

---

## 회사별 탐색 방법

### Eli Lilly ★ 경로가 해시라 추측 불가

차트덱 PDF 는 `investor.lilly.com/static-files/<uuid>` 에 있다. **UUID 는 추측할 수 없다.**
IR 페이지 HTML 을 받아 `<a>` 의 텍스트–URL 쌍을 파싱해야 한다.

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
curl -sSL -A "$UA" "https://investor.lilly.com/webcasts-and-presentations" -o lly_wp.html

PYTHONUTF8=1 py -c "
import re,html
s=open('lly_wp.html',encoding='utf-8',errors='replace').read()
for m in re.finditer(r'<a[^>]*href=\"([^\"]*static-files/[^\"]+)\"[^>]*>(.*?)</a>', s, re.S|re.I):
    t=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip()
    if 'Presentation' in t: print(f'{t:45s} {m.group(1)}')
"
```

찾은 제목은 `Q{n} {연도} Lilly Presentation` 형식이다.
`Q{n} {연도} Lilly Press Release` · `Q{n} {연도} Financial Workbook` 도 같은 목록에 있다.

| 문서 | 경로 (2025) |
|---|---|
| Q1 차트덱 | `/static-files/761fadb8-b911-46d5-85b3-8bac4e054d73` |
| Q2 차트덱 | `/static-files/b7c7e82b-e667-42ba-827c-1faecba3e4c8` |
| Q1 릴리스 | PRNewswire `lilly-reports-first-quarter-2025-...-302443401.html` |
| Q2 릴리스 | PRNewswire `lilly-reports-second-quarter-2025-...-302524245.html` |

> ⚠️ **SEC 8-K 의 `q{n}25lillysalesandearningsp.htm` 은 프레스릴리스지 프레젠테이션이 아니다.**
> 파일명의 `p` 를 presentation 으로 오해하기 쉽다. 이번에 한 번 헛짚었다.

---

### Merck — 경로가 규칙적

```
https://www.merck.com/wp-content/uploads/sites/124/{연도}/{월}/{분기}-Merck-Earnings-Presentation.pdf
```

| 문서 | 확인된 경로 |
|---|---|
| Q2 2025 차트덱 | `.../2025/07/2Q25-Merck-Earnings-Presentation.pdf` ✅ |
| Q1 2025 차트덱 | `.../2025/04/1Q25-...` ❌ 404 · `.../2026/02/1Q25-...` ❌ 404 |

`{월}` 은 **발표 월**이다 (Q2 → 07). Q1 은 04 로 추정했으나 실패했으므로
`merck.com/events/merck-co-inc-q{n}-2025-earnings-call/` 페이지를 렌더링해 링크를 확인해야 한다
(정적 `curl` 로는 JS 렌더링 전이라 PDF 링크가 안 나온다).

릴리스는 SEC EDGAR 가 가장 안정적이다.

| 문서 | 경로 |
|---|---|
| Q2 2025 릴리스 | SEC EX-99.1 `edgar/data/310158/000110465925071380/tm2521736d1_ex99-1.htm` |
| Q1 2025 릴리스 | `merck.com/news/merck-announces-first-quarter-2025-financial-results/` |

> SEC 는 **User-Agent 에 연락 가능한 이메일**을 요구한다. 없으면 차단될 수 있다.

---

### Pfizer — Q4CDN 직접 경로

```
https://s206.q4cdn.com/795948973/files/doc_financials/{연도}/q{n}/...
```

| 문서 | 경로 |
|---|---|
| Q2 2025 릴리스 | `.../2025/q2/Q2-2025-PFE-Earnings-Release-FINAL.pdf` |
| Q2 2025 차트덱 | `.../2025/q2/Q2-2025-Earnings-Charts-FINAL.pdf` |
| danuglipron 중단 | `pfizer.com/news/press-release/press-release-detail/pfizer-provides-update-oral-glp-1-receptor-agonist` |
| Q1 2025 릴리스 | BusinessWire `20250429774693` — **미확보** |

---

## 수집 후 반드시 할 것

```bash
# 1) 다운로드 실패로 남은 0바이트 파일 제거
#    그대로 두면 extract_pdf_text.py 가 "No /Root object!" 로 전체 중단한다
find inputs -name "*.pdf" -size -1k -print -delete

# 2) PDF 인지 확인
head -c 8 inputs/<파일>.pdf     # %PDF- 로 시작해야 한다

# 3) 추출
PYTHONUTF8=1 py skills/ir-deck-diff/scripts/extract_pdf_text.py
```

`Sources` 시트의 `로컬 사본 (inputs/)` 열과 `검증 상태` 를 함께 갱신한다.
**URL 만 있고 로컬 사본이 없는 행은 사실상 미검증이다.**

---

## 파일명 규칙

```
<티커>-Q<분기>-<연도>-Earnings-Release[-<보조>].<확장자>
<티커>-Q<분기>-<연도>-Earnings-Presentation.pdf
<티커>-<YYMMDD>-<제목>.pdf                        # 개별 프레스릴리스
```

예: `LLY-Q2-2025-Earnings-Presentation.pdf` · `MRK-Q2-2025-Earnings-Release-SEC-EX99-1-20250729.html`

HTML 원문은 그대로 `inputs/` 에 둔다. 평문 변환본은 `.ir_work/` 에 두고 커밋하지 않는다.
