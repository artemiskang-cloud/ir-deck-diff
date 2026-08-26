# Eli Lilly · Merck 2025 Q1–Q2 IR Diff 검증 리포트

| 항목 | 값 |
|---|---|
| 검증일 | 2026-08-26 |
| 대상 정답지 | `outputs/bigpharma_pipeline_diff_dataset_2025Q1-Q2.xlsx` (v2 → v3) |
| 원문 | 릴리스 4종 + 차트덱 3종 (Merck Q2 33쪽 · Lilly Q1 53쪽 · Lilly Q2 54쪽) |
| 이벤트 재현율 | **Lilly 31% · Merck 42%** (v1 행 수 / v4 확정 행 수) |
| Diff 재현율 | **Lilly 11% · Merck 23%** |
| 백업 | `_archive_v2_*.xlsx` (v3 이전) · `_archive_v3_*.xlsx` (v4 이전) |

> v2 시점에서 Lilly·Merck 행은 전량 `미검증 (v1 초안 유지)`였다.
> 이 리포트는 그 27행을 원문과 1:1 대조한 결과다.

---

## 0. 입력 완결성 (STEP 1 게이트)

| 회사·분기 | 실적 릴리스 | 실적 차트덱 | 게이트 |
|---|:---:|:---:|:---:|
| Eli Lilly Q1 (2025-05-01) | ✅ 확보 | ✅ 확보 (53쪽) | ✅ 통과 *(v4)* |
| Eli Lilly Q2 (2025-08-07) | ✅ 확보 | ✅ 확보 (54쪽) | ✅ 통과 *(v4)* |
| Merck Q1 (2025-04-24) | ✅ 확보 | ❌ 미확보 | ⚠️ 부분 통과 |
| Merck Q2 (2025-07-29) | ✅ 확보 | ✅ 확보 (33쪽) | ✅ 통과 |

확보한 원문은 전부 `inputs/`에 저장했고 `Sources` 시트의 `로컬 사본` 열에 연결했다.

**차트덱 미확보 3개 분기의 행은 `원문 검증 완료 (릴리스 단독) [v3]`로 표시했다.**
릴리스 단독 분석은 단계 이동을 구조적으로 놓친다 — 아래 1-3이 그 증거다.

### 공식 diff 표 발견 여부

Merck Q2 차트덱에는 Pfizer의 `Summary Updates to Pipeline Progress`에 해당하는
**공식 diff 표가 없다.** 대신 치료영역별 서술 슬라이드(p.24–27)와
`Key second half dates and milestones`(p.28, 카탈리스트 대응물)가 있다.

> 회사마다 차트덱 구조가 다르다. 공식 diff 표가 없으면 **카탈리스트 슬라이드가 유일한 잔존 확인 수단**이 된다.

---

## 1. 채점 요약

### 이벤트 원장

| 회사 · 분기 | v2 행 | v3 확정 행 | 재현율 | 누락 |
|---|---:|---:|---:|---:|
| Eli Lilly Q1 | 5 | 8 | 62% | 3 |
| Eli Lilly Q2 | 6 | 14 | 43% | 8 |
| Merck Q1 | 6 | 10 | 60% | 4 |
| Merck Q2 | 9 | 26 | 35% | 17 |
| **합계** | **26** | **58** | **45%** | **32** |

### Diff 판정

| 회사 | v2 행 | v3 확정 행 | 재현율 |
|---|---:|---:|---:|
| Eli Lilly | 3 | 14 | 21% |
| Merck | 5 | 22 | 23% |

### 판정 오류 (행은 있으나 내용이 틀림)

| 구분 | 건수 |
|---|---:|
| 사실 오류 (원문과 배치) | 2 |
| 행 병합 (절대규칙 4 위반) | 3 |
| 부정 요소 소실 (절대규칙 5 위반) | 2 |
| 출처 오귀속 (릴리스에 없는 사실을 릴리스 출처로 기재) | 3 |
| 회사별 기준 불일치 (절대규칙 8 위반) | 2 |

---

## 2. 판정 오류 상세

### 2-1. ★ Merck HRS-5346 — 사실 오류

| | 내용 |
|---|---|
| 정답지 주장 | Q2 상태 = "Q2 릴리스 미언급" → 판정 `관찰` |
| 원문 | Q2 릴리스 **헤드라인 불릿**: "GAAP and Non-GAAP EPS Include a Charge of $0.07 per Share for Closing of Hengrui Pharma License Agreement" |
| 근거 | `MRK_Q2` 릴리스 line 25–26, 107–108, 401–402, 424–425 |
| 조치 | 판정 `관찰` → **`무변화`**, 단계코드_Q2 = 2, 재무 임팩트 = 선급금 $200M / EPS −$0.07 |

거래는 Q2에 **종결**됐고 릴리스 최상단에 있었다. 파이프라인 섹션만 훑으면 잡히지 않고
재무 섹션에 나타나는 유형 — Pfizer `SSGJ-707`(IPR&D $1.35B → EPS −$0.20)과 정확히 같은 구조다.

### 2-2. ★ Eli Lilly Jaypirca — 서로 다른 트랙을 한 행에 병합

| | 내용 |
|---|---|
| 정답지 주장 | 단일 행. Q1 `CHMP 긍정의견`(코드 4) → Q2 `Ph3 H2H 충족`(코드 3), 이동 **−1**, 판정 `진전` |
| 원문 (Q1) | "Jaypirca ... recommended by CHMP ... **Jaypirca was approved in the EU subsequent to the positive CHMP opinion.**" |
| 원문 (Q2) | "met its primary endpoint in a head-to-head Phase 3 trial versus Imbruvica (ibrutinib) in CLL/SLL" |
| 조치 | 2행으로 분할 |

두 가지가 동시에 틀렸다.

1. Q1 릴리스는 CHMP 권고에서 멈추지 않고 **EU 승인 완료**까지 명시한다 → 코드 4가 아니라 **5**.
2. 허가 트랙과 임상 트랙은 서로 다른 사건이다. 한 행에 합치면 **가짜 음수 이동(−1)** 이 생기고,
   정답지는 그 가짜 신호를 "음수 이동을 후퇴로 읽지 말라"는 교육 사례로 설명하고 있었다.
   행을 나누면 두 행 모두 이동값 없이 `관찰` / `신규`로 깨끗하게 판정된다.

### 2-3. ★ Merck Q2 — 부정 결과 2건 전량 소실 (절대규칙 5)

원문 Q2 릴리스 종양 문단에 명시된 Ph3 1차지표 **미충족** 2건이 정답지에 아예 없었다.

| 시험 | 원문 |
|---|---|
| **KEYNOTE-937** (간세포암) | "KEYTRUDA did not show a statistically significant improvement in the primary endpoint of recurrence-free survival" |
| **LEAP-014** (1L 전이성 ESCC) | "did not show a statistically significant improvement in its primary endpoint of OS compared to KEYTRUDA plus chemotherapy" |

Pfizer `EMBARK` 단독요법 OS 유의성 미달 누락과 **동일 패턴**이다.
v2가 Pfizer에서 이 결함을 고치고도 Merck에서 같은 유형을 놓친 것은 절대규칙 8 위반이다.

### 2-4. 출처 오귀속 — 릴리스에 없는 사실을 릴리스 출처로 기재

| 정답지 기재 | 릴리스 원문 등장 횟수 | 조치 |
|---|---:|---|
| Lilly Q1 orforglipron "`ACHIEVE-1`" | **0회** | ~~시험명 삭제~~ → **v4에서 복원, 출처를 차트덱으로 정정** |
| Lilly Q2 orforglipron "`ATTAIN-1`" | **0회** | ~~시험명 삭제~~ → **v4에서 복원, 출처를 차트덱으로 정정** |
| Merck Q1 DOR/ISL "`48주` 바이러스 억제" | **0회** | 수치 삭제 (유지) |

> ⚠️ **이 절의 v3 조치 2건은 틀렸다.** Lilly 차트덱을 확보한 뒤 확인한 결과
> `ACHIEVE-1`(덱 6회)·`ATTAIN-1`(덱 10회)은 **차트덱에 실재한다.** v1의 기재는 옳았고
> **출처만 틀렸다.** 상세는 [7절](#7--v4-eli-lilly-차트덱-확보-후-재검증) 참조.

`48주` 는 Lilly 차트덱에도 없어 삭제를 유지했다.
(대조군: Lilly Q2 `SURPASS CVOT`·`SURMOUNT-5`는 릴리스 원문에 실재 → 유지)

### 2-5. 행 병합 (절대규칙 4)

| 대상 | v2 | 원문 사건 수 | v3 |
|---|---|---:|---|
| Lilly Q2 `Kisunla` | 1행에 "FDA 라벨 + CHMP 긍정의견 + 호주 허가" | 3 | 3행 |
| Merck Q2 `WINREVAIR` | 1행에 "우선심사 + HYPERION" | 3 | 3행 |
| Merck Q2 `ENFLONSIA` | 1행에 "FDA 승인 + CDC 권고" | 2 | 2행 |

`WINREVAIR` 병합에서는 **일본 MHLW 승인(AIRWIN)** 과 **PDUFA 2025-10-25**가 함께 소실됐다.

### 2-6. 회사별 기준 불일치 (절대규칙 8)

| 같은 패턴 | 잡은 쪽 | 놓친 쪽 |
|---|---|---|
| 외부 유입 자산 (L/I·M&A) | Merck `HRS-5346` ✅, Merck `ensifentrine` ✅ | Lilly `STX-478`(Scorpion, IPR&D $1.57B) ❌, `Verve` ❌, `SiteOne` ❌ |
| 규제 승인 이벤트 | Merck Q2 `ENFLONSIA` FDA 승인 ✅ | Merck Q1 EC 승인 4건 전량 ❌ |

---

## 3. 누락 이벤트 상세 (주요 건)

### Eli Lilly Q1 — 3건

| 자산 | 원문 위치 | 왜 중요한가 |
|---|---|---|
| `Omvoh` (mirikizumab) 크론병 2년 데이터 | Clinical 불릿 | — |
| `donanemab` CHMP 의견 관련 성명 | Regulatory 불릿 | **Q2 Kisunla `진전` 판정의 기준선.** 이 행이 없어 Q1→Q2 diff 자체가 성립하지 않았다 |
| `STX-478` (Scorpion 인수) | 재무 섹션 | IPR&D **$1.57B → EPS −$1.72**, 실효세율 11.6%→20.2%. 파이프라인 유입 + 재무 이벤트 |

### Eli Lilly Q2 — 8건

`Kisunla` CHMP 긍정의견 / `Kisunla` 호주 승인 / `Kisunla` 3년 데이터 / `Amyvid` 라벨 갱신 /
`orforglipron` T2D NEJM 완전결과 / `Zepbound` vs Wegovy SURMOUNT-5 우월성 /
**`Verve Therapeutics` 인수** / **`SiteOne Therapeutics` 인수**

### Merck Q1 — 4건 (전부 규제 승인)

`KEYTRUDA`+화학요법 중피종 EC 승인 / `WELIREG` EC 조건부 승인 2개 적응증 /
`CAPVAXIVE` EC 승인 / `GARDASIL 9` 중국 남성 승인

### Merck Q2 — 17건

부정 결과 2건(2-3) 외에 `KEYNOTE-B96`, `WELIREG` 일본·FDA 승인, `KEYTRUDA`+`Trodelvy` ASCENT-04(35%↓),
`zilovertamab vedotin` WaveLINE-003, `I-DXd` Ph3 3건, `sotatercept` 일본 승인, `HRS-5346` 거래 종결 등.

---

## 4. ★ 차트덱 전용 정보 — Pfizer 패턴의 재현

Merck Q2 차트덱을 확보해 릴리스와 등장 횟수를 대조했다.

```
자산/시험                릴리스   차트덱
ulonivirine                 0        2     <== 차트덱 전용
IDeate-Lung02               0        1     <== 차트덱 전용
CADENCE                     0        1     <== 차트덱 전용
CORALreef Outcomes          0        (p.25 서술)  <== 차트덱 전용
bevacizumab (B96 병용)      0        1     <== 차트덱 전용
IDeate-Prostate01           1        1
MK-8527                     2        6
```

Pfizer에서 `sasanlimab : release=0 / charts=3` 이 `Ph3 → 허가신청` 진입을 통째로 삭제했던 것과
**정확히 같은 구조가 Merck에서도 재현됐다.**

특히 `islatravir + ulonivirine`(주1회 경구 HIV 치료 조합)은 릴리스에 단 한 번도 나오지 않는
**신규 조합 자산**이다. 릴리스만 읽었다면 존재 자체를 몰랐을 행이다.

### ★ 미언급 ≠ 소멸 — `pembrolizumab SC`

| | 내용 |
|---|---|
| Q1 | 미국·EU 심사중, PDUFA 2025-09-23 (코드 4) |
| Q2 릴리스 | **언급 없음** |
| Q2 차트덱 p.28 | `Key second half dates and milestones` → "Subcutaneous pembrolizumab ... PDUFA date September 23rd" |
| 판정 | `무변화` (소멸 아님) |

Pfizer `danuglipron`이 차트덱 p.23 카탈리스트에 잔존해 있던 것과 같다.
**차트덱 없이 릴리스만 봤다면 이 행은 유령 소멸이 됐다.**

---

## 5. 재무 ↔ 파이프라인 연결

| 파이프라인 사건 | 재무 귀결 | 정답지 v2 |
|---|---|---|
| Lilly `STX-478` (Scorpion 인수, Q1) | 취득 IPR&D $1.57B → **EPS −$1.72** | ❌ 행 자체 없음 |
| Lilly `Verve`·`SiteOne` 인수 (Q2) | 취득 IPR&D **EPS −$0.14** | ❌ 행 자체 없음 |
| Merck `HRS-5346` 거래 종결 (Q2) | 선급금 $200M → R&D 계상, **EPS −$0.07** | ❌ "미언급"으로 오판 |

세 건 모두 **파이프라인 이벤트인 동시에 재무 이벤트**다. Pfizer `SSGJ-707`에서 확인한 축이
Lilly·Merck에도 그대로 존재하며, v2는 세 건 모두 연결을 놓쳤다.

---

## 6. 정답지 수정 내역

| 구분 | 건수 |
|---|---:|
| 행 추가 (Events) | 32 |
| 행 추가 (Diff) | 27 |
| 행 분할 | 4 |
| 내용 보정 | 12 |
| 판정 수정 | 2 |
| 출처 추가·갱신 | 5 |
| **개정이력_v3 총 기록** | **70** |

| 시트 | v2 | v3 |
|---|---:|---:|
| `Events_Q1` | 15행 | **23행** |
| `Events_Q2` | 27행 | **53행** |
| `Diff_정답지` | 17행 | **46행** |
| `Sources` | 8행 | **9행** |

- 백업: `outputs/_archive_v2_bigpharma_pipeline_diff_dataset_2025Q1-Q2.xlsx`
- 갱신본: `outputs/bigpharma_pipeline_diff_dataset_2025Q1-Q2.xlsx` (파일명 유지)
- 신규 시트: `개정이력_v3` (변경 1건 = 1행 + 근거)

---

## 7. 미해결 / 다음 작업

- [ ] **Eli Lilly Q1·Q2 차트덱 미확보.** Lilly IR 사이트의 실적 프레젠테이션 PDF는 URL이 해시 기반이라
      자동 탐색에 실패했다. Merck Q2에서 릴리스 대비 5건이 차트덱에만 있었으므로, Lilly 14행에도
      같은 규모의 단계 이동 누락이 남아 있을 가능성이 높다.
- [ ] **Merck Q1 차트덱 미확보.** `1Q25-Merck-Earnings-Presentation.pdf` 경로 추정 실패(404).
- [ ] **Pfizer Q1 릴리스 미확보** — `Events_Q1`의 Pfizer 5행 중 4행이 여전히 `미검증`이다.
      `Sources / PFE_Q1`도 `미검증`으로 남아 있다.
- [ ] 파이프라인 페이지 PDF 미확보 → 진짜 `중단` 판정은 여전히 불가. 현재 전부 `관찰`로 보류.

---

## 8. 검증 방법

- **원문 확보**: `curl`로 릴리스 HTML 4종·차트덱 PDF 1종 다운로드 → `inputs/` 저장
- **텍스트 추출**: HTML은 태그 제거 후 평문화, PDF는 `pdfplumber` 전문 추출(쪽 구분자 삽입) → `.ir_work/`
- **대조 방식**: 정답지 27행을 릴리스 `Regulatory` / `Clinical` / `Other` / `Pipeline and Portfolio Highlights`
  섹션과 1:1 대조. 수치·시험명은 `grep` 정확 일치로 존재 여부 확인
- **교차 점검**: 자산별 등장 횟수를 릴리스 ↔ 차트덱 간 비교 (릴리스 0회 = 누락 후보)
- **이벤트 분모 정의**: 파이프라인·규제·BD 사건만. 순수 상업/제조/인사 이벤트는 제외
  (Merck Animal Health 승인 2건은 분모에서 제외)
- **좌표 검증**: Merck Q2 차트덱은 서술형 슬라이드 구조로 다단 표가 없어 x좌표 검증 대상이 없었다.
  (Pfizer 차트덱 p.24 같은 표가 있었다면 `verify_table_columns.py` 필수)

---

## 7. ★ v4 — Eli Lilly 차트덱 확보 후 재검증

### 7-1. 확보 경로

`investor.lilly.com/webcasts-and-presentations` HTML에서 `<a>` 텍스트–URL 쌍을 파싱해
`Q1 2025 Lilly Presentation`(53쪽) · `Q2 2025 Lilly Presentation`(54쪽)의
`static-files/<uuid>` 경로를 찾았다. 경로가 해시라 검색·추측으로는 도달할 수 없다.

### 7-2. ★ Lilly는 공식 diff 표를 발행한다

| 슬라이드 | 내용 |
|---|---|
| **p.16 `Lilly Select NME and NILEX Pipeline`** | 5단계 열(PHASE 1/2/3 · REG REVIEW · APPROVED) 전체 파이프라인 표. Q2 덱 부제 **`UPDATES SINCE APRIL 29, 2025`** — Q1 실적발표일 기준, **우리 비교 구간과 날짜까지 일치** |
| **p.17 `Potential Key Events 2025`** | 카탈리스트 목록. `NEW SINCE LAST UPDATE` 표시 + 달성 마커 |

Pfizer p.24 `Late-Stage Development Pipeline Progress`와 같은 성격의 **회사 발행 정답지**다.

### 7-3. 좌표 · 색상 검증 기록

```
LLY Q2 차트덱 p.16 (960 x 540 pt)

헤더  PHASE 1 → x0=135.7~168.5 | PHASE 2 → 356.0~388.9 | PHASE 3 → 574.3~607.2
      REG REVIEW → 732.6~782.6 | APPROVED → 851.7~895.8
본문 서브열  59 / 160 (P1) · 279 / 380 (P2) · 495 / 596 (P3) · 713 (REG)

판정  PI3Kα INH (STX-478)        x0= 59.3 → PHASE 1   (v3는 단계 공란이었음)
      NAV 1.8 INH (STC-004)      x0= 59.3 → PHASE 1   (SiteOne 인수 자산)
      PCSK9 EDITOR (VERVE-102)   x0=160.1 → PHASE 1   (Verve 인수 자산 1)
      ANGPTL3 EDITOR (VERVE-201) x0=160.1 → PHASE 1   (Verve 인수 자산 2)
      PTK7 ADC                   x0= 59.3 → PHASE 1
      TIRZEPATIDE (T1D)          x0=596.0 → PHASE 3

색상  이름줄 검정 (0.0,)             = 변경 (ADDITION / REMOVAL / ACHIEVED)
      이름줄 회색 (0.129,)           = 미변경
      p.17 청색 ✓+ (0, .349, .62)    = 달성 — 긍정
      p.17 적색 ✓- (.659, .11, .078) = 달성 — 부정
```

> **변경 표시는 텍스트가 아니라 색상에 있다.** `extract_text()`만 쓰면 이 신호가 전부 소실된다.

### 7-4. ★★ v3의 판단 오류 — 자기 정정

v3는 `ACHIEVE-1`·`ATTAIN-1`을 **"릴리스 원문에 없다"는 이유로 삭제**했다.

| | 릴리스 | 차트덱 |
|---|---:|---:|
| `ACHIEVE-1` | 0회 | **6회** (Q1 덱 p.17 `[ACHIEVE-1 ✓+ /2/3/4/5]`) |
| `ATTAIN-1` | 0회 | **10회** (Q2 덱 p.14–15 전용 데이터 슬라이드 + p.17) |

**v1의 기재는 옳았고 출처만 틀렸다.** 차트덱 없이 판정하면 틀린다는 이 저장소의 교훈을
검증 작업 자체가 재현했다. v4에서 복원하고 출처를 차트덱으로 정정했다.

`ATTAIN-1` 안전성 데이터(이상반응 중단률 5.1 / 7.7 / 10.3%, 오심 최대 35.9%)도 차트덱 p.15에만
있어 v3까지 **부정 요소가 전량 비어 있었다** — 절대규칙 5 위반이 하나 더 있었던 셈이다.

> 이 사례로 **절대 규칙 9**를 신설했다. *출처가 불명이면 삭제가 아니라 `출처 미확인`으로 표기한다.*

### 7-5. ★★ 회사가 직접 표시한 부정 신호 — `tirzepatide` HFpEF

Q1 덱 p.17 `REGULATORY ACTIONS` 항목 `Tirzepatide for HFpEF [US ✓- / EU]`.

같은 슬라이드의 다른 달성 항목은 전부 **청색 `✓+`**(RGB 0, 0.349, 0.62)인데
이 항목만 **적색 `✓-`**(RGB 0.659, 0.11, 0.078)다. **릴리스 언급 0회.**

Lilly가 자사 카탈리스트 슬라이드에서 부정 마커를 붙인 **유일한 항목**이며,
릴리스만 읽으면 이 회사의 공식 부정 신호를 통째로 놓친다.

### 7-6. 릴리스 0회 / 차트덱 전용 (Lilly)

```
자산 · 시험              릴리스   차트덱    무엇을 놓치나
olomorasib                  0       16    Ph3 종양 프로그램 전체 (KRAS G12C)
ATTAIN-1                    0       10    비만 피벗탈 시험명 + 안전성 데이터
type 1 diabetes             0       10    Ph3 신규 개시
hypertension                0        9    Ph3 신규 개시
ACHIEVE-1                   0        6    T2D 피벗탈 시험명
VERVE-102 / VERVE-201       0        6    인수 자산이 2개라는 사실
BRUIN CLL-314               0        3    헤드투헤드 Ph3 시험명
PTK7 / STC-004              0        3    Ph1 신규 자산
HFpEF                       0        2    유일한 공식 부정 신호
```

`olomorasib`은 두 분기 릴리스 어디에도 나오지 않는다. **후기단계 종양 프로그램 하나가
릴리스에서 통째로 비가시**이며, Q2에만 Ph3 두 건(절제 보조 / 비절제 NSCLC)이 개시됐다.

### 7-7. v4 수정 내역

| 구분 | 건수 |
|---|---:|
| ★정정 (v3 오류 되돌림) | 3 |
| 행 추가 (Events) | 12 |
| 행 추가 (Diff) | 13 |
| 행 분할 (Verve → VERVE-102 / VERVE-201) | 1 |
| 단계 확정 (좌표 검증) | 4 |
| 출처 추가 (차트덱 2종) | 2 |
| **개정이력_v4 총 기록** | **33** |

| 시트 | v3 | v4 |
|---|---:|---:|
| `Events_Q1` | 23행 | **27행** |
| `Events_Q2` | 53행 | **62행** |
| `Diff_정답지` | 46행 | **59행** |
| `Sources` | 9행 | **11행** |

Eli Lilly 행은 v2에서 **9행**이었고 v4에서 **62행**이다.

### 7-8. v4 기준 최종 채점

| 회사 · 분기 | v1 행 | v4 확정 행 | 재현율 |
|---|---:|---:|---:|
| Eli Lilly Q1 | 5 | 12 | 42% |
| Eli Lilly Q2 | 6 | 23 | 26% |
| Merck Q1 | 6 | 10 | 60% |
| Merck Q2 | 9 | 26 | 35% |
| Pfizer Q2 | 6 | 13 | 46% |
| **합계** | **32** | **84** | **38%** |
