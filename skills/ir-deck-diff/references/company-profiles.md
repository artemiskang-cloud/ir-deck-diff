# 회사별 프로파일 — 문서 위치 · 차트덱 구조 · 색상 코드

**새 분기 자료를 받으면 이 파일부터 본다.** 회사별 IR 사이트 구조는 잘 바뀌지 않는다.
여기가 이 정보의 단일 출처다.

> 등록되지 않은 회사는 아래 **"새 회사 등록 절차"** 를 따르고, 알아낸 것을 이 파일에 추가한다.

---

## 요약 — 차트덱에서 찾을 세 슬라이드

| | Pfizer | Eli Lilly | Merck |
|---|---|---|---|
| **공식 diff 표** | ✅ p.24 `Summary Updates to Pipeline Progress` | ✅ p.16 `Select NME and NILEX Pipeline` | ❌ **없음** |
| **비교 기간 명시** | ✅ `April 29 – August 4, 2025` | ✅ `UPDATES SINCE <이전 발표일>` | — |
| **카탈리스트** | p.23 `Select 2025 Pipeline Catalysts` | p.17 `Potential Key Events 2025` | p.28 `Key second half dates and milestones` |
| **변경 표시 방식** | 표 내 구분 | **글자 색상** | 없음 (서술형) |
| **덱 쪽수** | ~28 | ~53 | ~33 |

쪽수는 2025년 기준이며 분기마다 ±2쪽 움직인다. **이름으로 찾고 쪽수는 참고만 한다.**

---

## Eli Lilly (LLY)

### 문서 위치 — ★ 경로가 해시라 추측 불가

차트덱은 `investor.lilly.com/static-files/<uuid>`. **UUID 는 추측할 수 없다.**

```bash
PYTHONUTF8=1 py <스킬>/scripts/fetch_ir_docs.py \
  --discover https://investor.lilly.com/webcasts-and-presentations --filter Presentation
```

제목 형식 — `Q{n} {연도} Lilly Presentation` · `Q{n} {연도} Lilly Press Release` · `... Financial Workbook`

릴리스는 PRNewswire (`lilly-reports-{first,second,...}-quarter-{연도}-...`).

> ⚠️ SEC 8-K 의 `q{n}25lillysalesandearningsp.htm` 은 **프레스릴리스**지 프레젠테이션이 아니다.
> 파일명의 `p` 를 presentation 으로 오해하기 쉽다.

### p.16 — `Lilly Select NME and NILEX Pipeline` ★ 공식 diff 표

부제 **`UPDATES SINCE <이전 실적발표일>`**. 이 날짜가 비교 구간과 맞으면 표를 통째로 옮겨 적고 시작한다.

전체 파이프라인을 5단계 열로 배치하고, 각 단계가 **서브열 2개**로 나뉜다.

```
LLY Q2 2025 p.16 (960 x 540 pt) — 실측

헤더  PHASE 1  x0=135.7~168.5 | PHASE 2  x0=356.0~388.9 | PHASE 3  x0=574.3~607.2
      REG REVIEW x0=732.6~782.6 | APPROVED x0=851.7~895.8

본문 서브열 x0   59 / 160 → PHASE 1      279 / 380 → PHASE 2
                495 / 596 → PHASE 3      713       → REG REVIEW

한 항목 = 2줄    1줄 자산명(x0 = 서브열 시작) / 2줄 적응증(약 +9.6pt)
행 간격 ≈ 25pt
```

### ★ 변경 표시는 색상에 있다

```bash
PYTHONUTF8=1 py <스킬>/scripts/verify_table_columns.py inputs/<덱>.pdf 16 --colors
```

| 색상 | 위치 | 의미 |
|---|---|---|
| `(0.0,)` 검정 | p.16 자산명 줄 | **변경** — ADDITION / REMOVAL / ACHIEVED |
| `(0.129,)` 회색 | p.16 자산명 줄 | 미변경 |
| `(0.882, 0.145, 0.106)` 적색 | p.16 적응증 줄 | 적응증 표기 (변경과 무관) |
| `(0.0, 0.349, 0.62)` 청색 | p.17 `✓+` | 달성 — **긍정** |
| `(0.659, 0.11, 0.0784)` 적색 | p.17 `✓-` | 달성 — **부정** ★ |

범례(`ADDITION OR MILESTONE` / `REMOVAL` / `ACHIEVED`)는 우상단 `top < 85`.
세 범주는 색이 아니라 마커 도형으로 갈리므로 **텍스트만으로는 셋을 나눌 수 없다.**
실무적으로 `검정 = 변경` 만 판별하고, 세부 범주는 **직전 분기 덱과 집합 비교**로 확정한다.

### p.17 — `Potential Key Events 2025` ★ 카탈리스트

4개 구획 — `PHASE 3 INITIATIONS` · `REGULATORY SUBMISSIONS` · `PHASE 3 DATA DISCLOSURES` · `REGULATORY ACTIONS`

- 상단 `NEW SINCE LAST UPDATE` 표시
- 항목별 `✓+`(청) / `✓-`(적) 달성 마커
- 대괄호 안은 지역 또는 시험명 — `[US / EU / J]`, `[ATTAIN-1 / 2]`, `[BRUIN CLL-314]`

**시험명이 여기 있다. 릴리스에는 없는 경우가 많다.**
실측 — `ACHIEVE-1`(릴 0 / 덱 6) · `ATTAIN-1`(릴 0 / 덱 10) · `BRUIN CLL-314`(릴 0 / 덱 3).

### p.14–15 — 주요 시험 전용 데이터 슬라이드

분기 핵심 readout 에 전용 슬라이드가 붙는다. **부정 요소가 여기 있다.**
Q2 2025 `ATTAIN-1` 기준 — 체중 감소(p.14), **이상반응 중단률·오심률(p.15)**.
릴리스는 긍정 수치만 싣는다.

---

## Merck (MRK)

### 문서 위치 — 경로가 규칙적

```
https://www.merck.com/wp-content/uploads/sites/124/{연도}/{발표월}/{분기}-Merck-Earnings-Presentation.pdf
```

`{발표월}` 은 실적발표 월 (Q2 → `07`). 실측 — Q2 2025 는 `2025/07/2Q25-...` ✅.
**Q1 은 `2025/04` · `2026/02` 모두 404** 였다. 실패하면
`merck.com/events/merck-co-inc-q{n}-{연도}-earnings-call/` 를 확인한다 (정적 curl 로는 JS 렌더링 전이라 안 보임).

릴리스는 **SEC EDGAR EX-99.1** 이 가장 안정적. SEC 는 User-Agent 에 연락 가능한 이메일을 요구한다.

### 덱 구조

| 쪽 | 내용 |
|---|---|
| p.9 | `Advancing Early- and Late-Phase Pipeline` — 전략 요약(수치 없음) |
| p.11–20 | 재무 · 가이던스 |
| p.24 | 신규 편입 자산 소개 |
| **p.25–27** | 치료영역 업데이트 — 심폐 / 감염질환 / 종양 |
| **p.28** | ★ `Key second half dates and milestones` — 카탈리스트 대응물 |

**공식 diff 표가 없다.** p.28 이 `미언급 = 소멸` 오판을 막는 **유일한 근거**다.
실측 — Q2 릴리스에서 사라진 `pembrolizumab SC` 가 p.28 에 `PDUFA September 23rd` 로 남아 있었다.

**p.25–27 서술 슬라이드에 릴리스에 없는 사실이 섞여 있다.** Q2 2025 실측:

```
ulonivirine            릴 0 / 덱 2   p.26  주1회 경구 HIV 조합 자산
IDeate-Lung02          릴 0 / 덱 1   p.27  Ph3 3건 중 1건
CADENCE                릴 0 / 덱 1   p.28
CORALreef Outcomes     릴 0          p.25  등록 완료
bevacizumab (B96 병용)  릴 0 / 덱 1   p.27
```

---

## Pfizer (PFE)

### 문서 위치 — Q4CDN 직접 경로

```
https://s206.q4cdn.com/795948973/files/doc_financials/{연도}/q{n}/
    Q{n}-{연도}-PFE-Earnings-Release-FINAL.pdf
    Q{n}-{연도}-Earnings-Charts-FINAL.pdf
```

개별 프레스릴리스는 `pfizer.com/news/press-release/press-release-detail/<슬러그>`.

### 덱 구조

| 쪽 | 내용 |
|---|---|
| **p.23** | `Select 2025 Pipeline Catalysts` — 중단 자산도 잔존 (`danuglipron` 실측) |
| **p.24** | ★ `Summary Updates to Pipeline Progress` — 공식 diff 표, 기간 `April 29 – August 4, 2025` |
| 부록 | `Glossary: Select Pipeline Assets` — 자산별 현재 단계 (좌표 검증 대조군) |

p.24 좌표 실측:

```
헤더  Phase 2 → x0≈175 | Phase 3 → x0≈368 | Registration → x0≈562 | Approved → x0≈756
본문  SSGJ-707   x0=173 → Phase 2      (Advanced to Phase 3 열은 비어 있었다)
      Sasanlimab x0=560 → Registration
      Comirnaty  x0=753 → Approved
```

---

## 새 회사 등록 절차

1. **IR 페이지를 찾는다** — `<회사> investor relations events presentations`
2. **링크를 뽑는다**

   ```bash
   PYTHONUTF8=1 py <스킬>/scripts/fetch_ir_docs.py --discover <IR URL> --filter Presentation
   ```

   결과가 비면 JS 렌더링 페이지다. 다른 하위 페이지를 시도하거나 SEC EDGAR 8-K 를 본다.
3. **릴리스 + 차트덱을 받는다** — `--get <URL> --as <티커>-Q<분기>-<연도>-Earnings-Presentation.pdf`
4. **덱에서 세 슬라이드를 찾는다**

   ```bash
   PYTHONUTF8=1 py <스킬>/scripts/extract_pdf_text.py
   grep -n "PAGE \|Pipeline\|Catalyst\|Glossary\|Milestone\|Key Events\|UPDATES SINCE\|Progress" .ir_work/<덱>.txt
   ```
5. **표를 찾았으면 좌표와 색상을 잰다**

   ```bash
   PYTHONUTF8=1 py <스킬>/scripts/verify_table_columns.py inputs/<덱>.pdf <쪽> --colors
   PYTHONUTF8=1 py <스킬>/scripts/verify_table_columns.py inputs/<덱>.pdf <쪽> PHASE REG REVIEW APPROVED
   ```
6. **알아낸 것을 이 파일에 추가한다.** `fetch_ir_docs.py` 의 `REGISTRY` 에도 IR 페이지를 넣는다.

> 회사마다 덱 구조가 다르다. **공식 diff 표가 없으면 카탈리스트 슬라이드가 유일한 잔존 확인 수단**이다.
> 둘 다 없으면 그 사실을 리포트에 명시한다.

---

## 파일명 규칙

```
<티커>-Q<분기>-<연도>-Earnings-Release[-<보조>].<확장자>
<티커>-Q<분기>-<연도>-Earnings-Presentation.pdf
<티커>-<YYMMDD>-<제목>.pdf                          # 개별 프레스릴리스
```

HTML 원문은 그대로 `inputs/` 에 둔다. 평문 변환본은 `.ir_work/` 에 두고 커밋하지 않는다.
