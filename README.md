<div align="center">

# IR Deck Parser

**제약사 IR 자료에서 분기 간 파이프라인 변화를 추출·검증·채점하는 에이전트**

사람이 며칠 걸려 읽고도 절반을 놓치는 작업을, 근거를 남기면서 한 세션에 끝낸다.

<p>
<img alt="Python" src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white">
<img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-Agent%20Skill-D97757">
<img alt="pdfplumber" src="https://img.shields.io/badge/pdfplumber-%EC%A2%8C%ED%91%9C%20%2B%20%EC%83%89%EC%83%81%20%EA%B2%80%EC%A6%9D-4B8BBE">
<img alt="검증" src="https://img.shields.io/badge/%EC%8B%A4%EC%A6%9D-Pfizer%20%C2%B7%20Lilly%20%C2%B7%20Merck-0ca30c">
<img alt="dataset" src="https://img.shields.io/badge/%EC%A0%95%EB%8B%B5%EC%A7%80-v4%20%C2%B7%20148%ED%96%89-6f42c1">
</p>

</div>

---

<table>
<tr><td width="25%" align="center">

### 38%
**이벤트 재현율**<br>
<sub>수작업 데이터셋 v1<br>32 / 84</sub>

</td><td width="25%" align="center">

### 101행
**누락 이벤트**<br>
<sub>원문에 있었으나<br>v1에 없던 행</sub>

</td><td width="25%" align="center">

### 17건
**릴리스 0회 자산**<br>
<sub>차트덱에만 존재<br>3사 전부에서 발견</sub>

</td><td width="25%" align="center">

### 3건
**부정 결과 소실**<br>
<sub>Ph3 실패·부정 규제조치가<br>통째로 사라짐</sub>

</td></tr>
</table>

---

## 목차

[왜 만들었나](#왜-만들었나) · [빠르게 써보기](#빠르게-써보기) · [무엇이 나오는가](#무엇이-나오는가) · [분석 파이프라인](#분석-파이프라인) · [판정 규격](#판정-규격) · [**실증 결과**](#실증--pfizer--eli-lilly--merck-2025-q1q2) · [프로젝트 구조](#프로젝트-구조) · [설치](#설치) · [절대 규칙](#절대-규칙) · [한계](#한계-정직하게)

---

## 왜 만들었나

제약사 IR 자료는 한 분기에 **실적 릴리스 + 실적 차트덱 + 개별 프레스릴리스**로 나뉘어 나온다.
파이프라인 변화는 이 문서들에 **흩어져** 있고, 서술형 문단과 표에 **다른 형태로** 담긴다.

사람이 수작업으로 정리한 데이터셋을 원문으로 채점해봤다. 첫 대상은 Pfizer였다.

> **재현율 46%.** 13건 중 7건 누락. 그중 4건은 회사가 **직접 발행한 공식 diff 표**에 있던 것이었다.

원인은 판단력이 아니라 **입력 누락**이었다. 28쪽짜리 실적 차트덱을 안 읽었고,
그 차트덱 24쪽에 `Late-Stage Development Pipeline Progress, April 29 – August 4, 2025`
— 비교 구간이 날짜까지 일치하는, 사실상 무료 정답지가 있었다.

이후 Eli Lilly와 Merck로 검증을 넓혔고, **같은 결함이 회사를 바꿔가며 그대로 반복됐다.**

> 이 프로젝트는 그 실패를 **절차로 고정한** 에이전트다.
> 문서 완결성 점검을 하드 게이트로 걸고, 표는 좌표와 색상으로 검증하고, 판정은 결정 트리로 강제한다.

---

## 빠르게 써보기

**원문을 `inputs/` 에 넣고 한 줄 말하면 끝난다.**

```bash
# 1. IR 자료를 inputs/ 에 넣는다 — PDF·HTML 둘 다 받는다
cp ~/Downloads/*.pdf  inputs/      # 실적 차트덱 · 프레스릴리스
cp ~/Downloads/*.html inputs/      # 실적 릴리스

# 2. Claude Code 에서 한 줄
"inputs에 있는 IR 자료 분석해줘"
```

에이전트가 `ir-deck-diff` 스킬을 로드하고 STEP 0→7을 수행한다.
명시적으로 부르려면 `/ir-deck-diff`.

### 무슨 일이 일어나나

| | |
|---|---|
| **STEP 0** | `inputs/` 인벤토리. 0바이트·손상 파일을 먼저 걸러낸다 |
| **STEP 1** | 릴리스 / 차트덱 / 프레스릴리스로 분류. **차트덱이 없으면 여기서 멈추고**, 어느 문서를 어디서 받아 어떤 이름으로 넣을지 URL 까지 찍어 요청한다 |
| **STEP 2–4** | 추출 → 등장 횟수 교차 점검 → **좌표·색상 검증** |
| **STEP 5–7** | 정답지 대조 채점 → 판정 → 갱신 + 리포트 + 작업일지 |

**처음 보는 회사여도 된다.** `references/company-profiles.md` 의 *새 회사 등록 절차*가
덱에서 세 슬라이드(공식 diff 표 · 카탈리스트 · 글로서리)를 찾고 좌표·색상을 재는 법을 담고 있다.
알아낸 구조는 그 파일에 누적된다.

> **원문은 사용자가 직접 넣는다.** 에이전트가 묻지 않고 외부에서 받아오지 않는다.
> URL 을 못 찾겠으면 `fetch_ir_docs.py --discover` 로 링크를 찾아 건네주고, 받아올지는 사용자가 정한다.

---

## 무엇이 나오는가

| 산출물 | 위치 | 내용 |
|---|---|---|
| **구조화 데이터** | `outputs/*.xlsx` | 이벤트 원장 · Diff 판정 · 단계코드 · 재무 임팩트 · 출처(쪽수까지) |
| **검증 리포트** | `docs/*_검증리포트.md` | 채점 결과 · 누락 원인 · 좌표/색상 검증 기록 · 수정 내역 |
| **작업일지** | `worklogs/*.md` | 무엇을 어떤 근거로 바꿨나, 막힌 지점과 해결 방법 |
| **개정 이력** | 엑셀 시트 | 변경 1건 = 1행, **근거까지** |

모든 행에 `출처 구분`(문서 + 쪽수)과 `검증 상태`가 붙는다.
**원문 대조를 안 한 행은 `미검증`으로 표시된다 — 검증한 척하지 않는다.**

---

## 분석 파이프라인

```mermaid
flowchart TD
    A[STEP 0<br/>입력 인벤토리] --> B{STEP 1<br/>IR 패키지 완결성<br/>하드 게이트}
    B -->|차트덱 없음| B1[수집 시도 → 실패 시<br/>사용자 요청 · 한계 명시]
    B -->|통과| C[STEP 2<br/>텍스트 추출 + 섹션 지도]
    C --> D[STEP 3<br/>이벤트 추출<br/>자산 × 적응증 × 사건]
    D --> E[교차 점검<br/>자산별 등장 횟수]
    E --> F[STEP 4<br/>좌표 · 색상 검증<br/>표에서 뽑은 사실 전부]
    F --> G[STEP 5<br/>정답지 대조 채점<br/>정확 / 부분 / 누락]
    G --> H[STEP 6<br/>판정 결정 트리]
    H --> I[STEP 7<br/>정답지 갱신 + 리포트]

    style B fill:#fae9e9,stroke:#d03b3b,stroke-width:2px
    style E fill:#fdf3dd,stroke:#fab219,stroke-width:2px
    style F fill:#fdf3dd,stroke:#fab219,stroke-width:2px
```

### 사람이 놓치는 지점을 잡는 세 장치

<details open>
<summary><b>① 문서 완결성 하드 게이트 (STEP 1)</b></summary>

<br>

릴리스만 있으면 진행하지 않는다. 차트덱에서 반드시 찾을 세 슬라이드가 정해져 있다.

| 유형 | 이름 예시 | 왜 결정적인가 |
|---|---|---|
| **공식 diff 표** | Pfizer `Summary Updates to Pipeline Progress`<br>Lilly `Select NME and NILEX Pipeline` | **회사가 직접 만든 정답지.** 비교 기간이 명시됨 |
| **카탈리스트 목록** | Pfizer `Select 2025 Pipeline Catalysts`<br>Lilly `Potential Key Events 2025` | 중단된 자산도 잔존 → `미언급=소멸` 오판 방지 |
| **글로서리** | `Glossary: Select Pipeline Assets` | 자산별 현재 단계 확정 (좌표 검증의 대조군) |

</details>

<details open>
<summary><b>② 등장 횟수 교차 점검 (STEP 3)</b></summary>

<br>

한 문서에만 등장하는 자산은 그 문서를 빠뜨리면 **구조적으로** 못 잡는다. 이걸 정량으로 잡아낸다.

```
자산            프레스릴리스   차트덱   릴리스   판정
sasanlimab            0         3        0    <- 누락 후보
danuglipron           9         1        0    <- 누락 후보
PF-07275315           0         2        0    <- 누락 후보
Braftovi              0         6        6
```

<sub>실제 출력. 이 세 건이 정확히 수작업 데이터셋이 놓친 것들이다.</sub>

</details>

<details open>
<summary><b>③ 좌표 · 색상 검증 (STEP 4)</b></summary>

<br>

`pdfplumber.extract_text()`는 다단 표의 열을 뒤섞는다. 텍스트만 보면
"SSGJ-707이 Phase 3으로 진입"으로 읽힌다. x좌표를 찍으면 다르다.

```
헤더  Phase 2 → x0≈175 | Phase 3 → x0≈368 | Registration → x0≈562 | Approved → x0≈756
본문  SSGJ-707 x0=173  →  Phase 2      (Phase 3 열은 비어 있었다)
```

**변경 표시는 텍스트가 아니라 색상에 있다.** Lilly 차트덱을 예로 들면:

```
본문 이름줄 검정 (0.0,)           = 변경 항목 (ADDITION / REMOVAL / ACHIEVED)
본문 이름줄 회색 (0.129,)         = 미변경
카탈리스트 청색 ✓+ (0,.349,.62)   = 달성 — 긍정
카탈리스트 적색 ✓- (.659,.11,.078) = 달성 — 부정   ← 전 슬라이드에서 단 1건
```

텍스트만 추출하면 이 신호가 전부 소실된다.

</details>

---

## 판정 규격

```
자산 × 적응증 단위로 이전 분기 / 이번 분기 대조
│
├─ 이전 없음 · 이번 있음 ──────────────────→ 신규
│
├─ 이전 있음 · 이번 없음
│   ├─ 별도 중단 공시가 존재 ─────────────→ 중단  (근거 = 그 공시)
│   └─ 근거 없이 언급만 사라짐 ───────────→ 관찰  ★ 절대 '중단'이 아니다
│
└─ 둘 다 있음
    ├─ 단계코드 상승 ─────────────────────→ 진전
    ├─ 단계코드 하락
    │   ├─ 같은 트랙 ────────────────────→ 중단 / 후퇴
    │   └─ 다른 트랙 (허가 vs 임상) ───────→ 재판단  ★ 하락 ≠ 후퇴
    └─ 단계코드 동일
        ├─ 적응증이 다름 ────────────────→ 진전
        ├─ 긍정 + 부정 공존 ─────────────→ 혼재
        └─ 그 외 ───────────────────────→ 무변화
```

| | |
|---|---|
| **판정 어휘** | `중단` `진전` `신규` `혼재` `관찰` `무변화` — 6개 고정, 괄호 설명 금지 |
| **단계코드** | `0` 중단 · `1` Ph1 · `2` Ph2 · `3` Ph3 · `4` 허가신청·심사 · `5` 승인 · `(공란)` 미상 |

> **공란(미상)과 0(중단)을 절대 섞지 않는다.** 이 구분이 `관찰`과 `중단`을 가른다.

---

## 실증 — Pfizer · Eli Lilly · Merck 2025 Q1–Q2

원문 10종(릴리스 6 · 차트덱 3 · 프레스릴리스 1)을 확보해 수작업 데이터셋을 채점했다.
**세 회사 모두 같은 유형으로 무너졌다.**

### 회사별 채점

```
                    이벤트 재현율  (수작업 v1 → 원문 확정)

Pfizer   Q2  █████████░░░░░░░░░░░   46%    6 / 13
Lilly    Q1  ████████░░░░░░░░░░░░   42%    5 / 12
Lilly    Q2  █████░░░░░░░░░░░░░░░   26%    6 / 23
Merck    Q1  ████████████░░░░░░░░   60%    6 / 10
Merck    Q2  ███████░░░░░░░░░░░░░   35%    9 / 26
             ─────────────────────────────────────
             전체                    38%   32 / 84

                    Diff 판정 재현율

Pfizer       ████████████████████  100%   10 / 10
Merck        █████░░░░░░░░░░░░░░░   23%    5 / 22
Lilly        ██░░░░░░░░░░░░░░░░░░   11%    3 / 27
```

> **분모가 커진 것이 핵심이다.** Lilly Q2 재현율이 가장 낮은 이유는 그 분기 정답지가 특별히
> 부실해서가 아니라, **54쪽 차트덱을 확보하자 원문 이벤트가 23건까지 드러났기** 때문이다.
> 차트덱 없이 매긴 점수는 언제나 **분모가 과소평가된 낙관치**다.

### 결함 유형 × 회사 — 같은 패턴이 반복된다

| 결함 유형 | Pfizer | Eli Lilly | Merck |
|---|:---|:---|:---|
| **차트덱 전용 자산 누락** | `sasanlimab`<br><sub>릴 0 / 덱 3</sub> | `olomorasib`<br><sub>릴 0 / 덱 **16**</sub> | `ulonivirine`<br>`IDeate-Lung02` |
| **미언급 = 소멸 오판** | `danuglipron`<br><sub>덱 p.23 카탈리스트 잔존</sub> | `STX-478`<br><sub>덱 p.16 Ph1 잔존</sub> | `pembrolizumab SC`<br><sub>덱 p.28 마일스톤 잔존</sub> |
| **부정 결과 소실** | `EMBARK` 단독요법<br>OS 유의성 미달 | `tirzepatide` HFpEF<br><sub>회사 적색 부정 마커</sub> | `KEYNOTE-937` RFS 미달<br>`LEAP-014` OS 미달 |
| **행 병합 (1행 2사건)** | `Xtandi`<br><sub>EMBARK + ARCHES</sub> | `Kisunla` 3사건<br>`Jaypirca` 2트랙 | `WINREVAIR` 3사건<br>`ENFLONSIA` 2사건 |
| **수치 뭉갬** | `Braftovi`<br><sub>51%↓ · 47%↓ 소실</sub> | `ATTAIN-1` 안전성<br><sub>중단률·오심률 전량 소실</sub> | — |
| **출처 오귀속** | — | `ACHIEVE-1` · `ATTAIN-1`<br><sub>릴리스 아닌 차트덱</sub> | `48주`<br><sub>릴리스 등장 0회</sub> |
| **재무 연결 상실** | `SSGJ-707`<br><sub>IPR&amp;D $1.35B / EPS −$0.20</sub> | `STX-478`<br><sub>IPR&amp;D $1.57B / EPS −$1.72</sub> | `HRS-5346`<br><sub>$200M / EPS −$0.07</sub> |
| **구간 귀속 오류** | `danuglipron`<br><sub>4/14 공시 &lt; 4/29 발표</sub> | — | — |
| **회사별 기준 불일치** | `sasanlimab` 누락 ↔<br>Merck `WINREVAIR` 포착 | M&A 유입 3건 누락 ↔<br>Merck L/I 포착 | Q1 EC 승인 4건 누락 ↔<br>Q2 FDA 승인 포착 |

<sub>모든 항목은 원문 위치로 재현 가능하다. 상세 근거는 <code>docs/</code> 검증 리포트와 <code>worklogs/</code> 참조.</sub>

### 릴리스만 읽으면 보이지 않는 것

```
자산 / 시험              릴리스   차트덱     회사      무엇을 놓치나
─────────────────────────────────────────────────────────────────────────
olomorasib                  0       16     Lilly    Ph3 종양 프로그램 전체
ATTAIN-1                    0       10     Lilly    비만 피벗탈 시험명 + 안전성
type 1 diabetes             0       10     Lilly    Ph3 신규 개시
hypertension                0        9     Lilly    Ph3 신규 개시
ACHIEVE-1                   0        6     Lilly    T2D 피벗탈 시험명
VERVE-102 / VERVE-201       0        6     Lilly    인수 자산이 2개라는 사실
BRUIN CLL-314               0        3     Lilly    헤드투헤드 Ph3 시험명
HFpEF                       0        2     Lilly    ★ 유일한 공식 부정 신호
PTK7 / STC-004              0        3     Lilly    Ph1 신규 자산
ulonivirine                 0        2     Merck    주1회 경구 HIV 조합 자산
IDeate-Lung02               0        1     Merck    Ph3 3건 중 1건
CADENCE / CORALreef Out.    0        2     Merck    Ph3 진행 상황
sasanlimab                  0        3     Pfizer   Ph3 → 허가신청 진입
```

### 결정적 사례 4선

<table>
<tr><td width="50%" valign="top">

**① 차트덱 전용 프로그램**

Lilly `olomorasib` (KRAS G12C)

릴리스 등장 **0회** / 차트덱 **16회**.
Q2에만 Ph3 두 건이 새로 개시됐다.

> 릴리스만 읽었다면 **후기단계 종양
> 프로그램 하나가 통째로 안 보인다.**

</td><td width="50%" valign="top">

**② 미언급 ≠ 소멸**

Merck `pembrolizumab SC`

Q1 심사중 → Q2 릴리스 침묵.
차트덱 p.28 하반기 마일스톤에
**PDUFA 9/23 그대로 등재.**

> 차트덱 없이 판정했다면
> **유령 소멸**이 됐을 행.

</td></tr>
<tr><td width="50%" valign="top">

**③ 부정 결과 소실**

Merck `KEYNOTE-937` RFS 미충족
Merck `LEAP-014` OS 미충족
Lilly `tirzepatide` HFpEF `✓-`

Ph3 실패 2건 + 부정 규제조치 1건이
정답지에 **아예 없었다.**

> Pfizer `EMBARK` 누락을 고치고도
> 다른 두 회사에서 **재발.**

</td><td width="50%" valign="top">

**④ 병합이 만든 가짜 신호**

Lilly `Jaypirca`

허가 트랙과 임상 트랙을 한 행에 병합
→ 존재하지 않는 `이동 −1` 발생.
정답지는 그 가짜 신호를 **교육 사례로
설명**하고 있었다.

> 병합된 행은 틀린 판정뿐 아니라
> **그럴듯한 서사까지 만들어낸다.**

</td></tr>
</table>

<details>
<summary><b>④ 상세 — <code>Jaypirca</code> 병합 해부</b></summary>

<br>

```
v1/v2  Jaypirca   Q1 CHMP 긍정의견(4) ──▶ Q2 Ph3 H2H 충족(3)   이동 −1   진전
                                                                ↑
                                          허가 트랙과 임상 트랙을 한 행에 병합
                                          → 존재하지 않는 음수 이동이 발생

원문   Q1 릴리스: "Jaypirca was approved in the EU subsequent to the positive CHMP opinion"
                  → 코드 4가 아니라 5 (승인 완료까지 명시되어 있었다)

v4     Jaypirca — R/R CLL (허가 트랙)   Q1 EU 승인(5) ──▶ Q2 미언급         관찰
       Jaypirca — CLL/SLL (임상 트랙)   해당 없음     ──▶ BRUIN CLL-314(3)  신규
                                                        이동값 없음 · 가짜 신호 소멸
```

</details>

### 문서 커버리지 — 결함은 여기서 결정된다

```mermaid
flowchart LR
  subgraph OK["✅ 릴리스 + 차트덱"]
    A1["Pfizer Q2"]
    A2["Lilly Q1 · Q2"]
    A3["Merck Q2"]
  end
  subgraph PART["⚠️ 릴리스 단독"]
    B1["Merck Q1"]
  end
  subgraph NONE["❌ 미확보"]
    C1["Pfizer Q1"]
  end

  A1 --> R1["단계 이동 포착<br/>좌표·색상 검증 완료"]
  A2 --> R1
  A3 --> R1
  B1 --> R2["단계 이동 누락 가능성<br/>검증 상태 = 릴리스 단독"]
  C1 --> R3["미검증 4행 잔존"]

  style R1 fill:#0ca30c,color:#fff
  style R2 fill:#d97757,color:#fff
  style R3 fill:#8a8a8a,color:#fff
```

### 정답지 성장

| 시트 | v1 (수작업) | v2 (Pfizer) | v3 (릴리스 3사) | v4 (차트덱 반영) |
|---|---:|---:|---:|---:|
| `Events_Q1` | 15행 | 15행 | 23행 | **27행** |
| `Events_Q2` | 20행 / 9열 | 28행 / 14열 | 53행 | **62행** |
| `Diff_정답지` | 12행 / 6열 | 18행 / 13열 | 46행 | **59행** |
| 확보 원문 | 0종 | 3종 | 8종 | **10종** |
| 원문 검증 완료 행 | 0 | 24 | 118 | **144** |

<div align="center"><sub>

회사별 최종 행 수 — **Eli Lilly 62 · Merck 58 · Pfizer 28**

</sub></div>

### ⚠️ 이 저장소가 자기 자신에게 당한 것

v3 검증에서 `ACHIEVE-1`·`ATTAIN-1`을 **"릴리스 원문에 없다"는 이유로 삭제**했다.
이후 Lilly 차트덱을 확보하고 보니 **두 시험명 모두 차트덱에 있었다.**
v1의 기재는 옳았고 **출처만 틀렸던 것**이다.

> 차트덱 없이 판정하면 틀린다는 이 저장소의 핵심 교훈을, 검증 작업 자체가 그대로 재현했다.
> v4에서 복원하고 출처를 차트덱으로 정정했으며, `개정이력_v4`에 `★정정`으로 남겼다.
> **출처가 틀린 것과 사실이 틀린 것은 다르다** — 이후 절대 규칙에 반영했다.

---

## 프로젝트 구조

```
22차시-IR Deck 파서/
├─ inputs/                    분석 대상 IR 원문 10종 (읽기 전용으로 취급)
│   ├─ PFE-*.pdf                      릴리스 · 차트덱 · 프레스릴리스
│   ├─ LLY-*.html / *.pdf             Q1·Q2 릴리스 + Q1·Q2 차트덱
│   └─ MRK-*.html / *.pdf             Q1·Q2 릴리스 + Q2 차트덱
├─ outputs/
│   ├─ bigpharma_pipeline_diff_dataset_2025Q1-Q2.xlsx   정답지 (누적 갱신)
│   └─ _archive_v{1,2,3}_*.xlsx                         버전별 백업 (채점 근거)
├─ CLAUDE.md                  프로젝트 규칙 (실행 환경 · 절대 규칙 · 함정)
├─ docs/                      사람이 읽는 문서 — 시작점은 docs/README.md
│   ├─ README.md                      문서 지도 · 어디에 무엇을 쓸지
│   ├─ IR-Deck-Diff-작업지침서.md      전체 절차 · 함정 · 체크리스트
│   ├─ lly_mrk_2025q1-q2_검증리포트.md  Lilly · Merck 채점 결과 + 수정 내역
│   └─ references/                    ★ 다음 분기에 재사용하는 지식
│       ├─ IR원문-출처-카탈로그.md      회사별 원문 URL 패턴 · 탐색 방법
│       └─ 차트덱-슬라이드-지도.md      회사별 덱 구조 · 좌표 · 색상 코드
├─ worklogs/
│   └─ 2026-08-26_lly-mrk-원문검증.md  작업일지 (근거 · 배운 것)
├─ skills/ir-deck-diff/       ★ 에이전트 스킬 — 절차 + 실행 스크립트 (단일 출처)
│   ├─ SKILL.md                       STEP 0–7 · 결정 트리 · 절대 규칙 9개
│   ├─ references/
│   │   ├─ company-profiles.md        ★ 회사별 문서 위치 · 덱 구조 · 색상 코드 · 신규 회사 등록 절차
│   │   ├─ schema.md                  열 규격 · 판정 어휘 · 단계코드
│   │   └─ pitfalls.md                함정 목록
│   ├─ scripts/                       실행 스크립트 5종 (fetch · extract · mention · verify · inspect)
│   └─ templates/                     검증 리포트 템플릿
└─ README.md
```

**`docs/`는 사람이 읽는 문서, `skills/`는 에이전트가 실행하는 것.**
스크립트는 `skills/ir-deck-diff/scripts/` 한 곳에만 둔다 — 사본이 갈라지면 어느 게 진짜인지 알 수 없다.

> 새 분기 작업은 **[`docs/README.md`](docs/README.md)** 부터 본다.
> 원문을 받아올 때는 `docs/references/IR원문-출처-카탈로그.md`,
> 차트덱을 열었을 때는 `docs/references/차트덱-슬라이드-지도.md`.

### 정답지 엑셀 시트

| 시트 | 내용 |
|---|---|
| `README` | 버전 · 판정 어휘 · 단계코드 정의 · 한계와 정정 이력 |
| `Events_Q1` / `Events_Q2` | 이벤트 원장 (14열) |
| `Diff_정답지` | Q1→Q2 변화 판정 (13열) |
| `Sources` | 원문 URL + `inputs/` 로컬 사본 대응 + 검증 상태 |
| `개정이력_v2` · `_v3` · `_v4` | 변경 1건 = 1행 + 근거 (누적 126건) |

---

## 설치

```bash
git clone <this-repo>
cd 22차시-IR\ Deck\ 파서

# 1. 의존성
py -m pip install pdfplumber openpyxl

# 2. 스킬을 Claude Code 에 등록
cp -r skills/ir-deck-diff ~/.claude/skills/          # macOS / Linux / Git Bash
```

```powershell
# Windows PowerShell
Copy-Item -Recurse skills\ir-deck-diff "$env:USERPROFILE\.claude\skills\"
```

### 스크립트만 따로 쓰기

```bash
S=skills/ir-deck-diff/scripts

# STEP 1 — 원문이 없을 때 IR 사이트에서 링크 찾기
PYTHONUTF8=1 py $S/fetch_ir_docs.py --list lilly
PYTHONUTF8=1 py $S/fetch_ir_docs.py --discover <IR URL> --filter Presentation
PYTHONUTF8=1 py $S/fetch_ir_docs.py --totext inputs/릴리스.html   # HTML → 평문

# STEP 2–5
PYTHONUTF8=1 py $S/extract_pdf_text.py                           # 추출 + 섹션 지도
PYTHONUTF8=1 py $S/mention_counts.py sasanlimab olomorasib ...    # 누락 후보 탐지
PYTHONUTF8=1 py $S/verify_table_columns.py inputs/차트덱.pdf 16 --colors    # 변경 표시 색상
PYTHONUTF8=1 py $S/verify_table_columns.py inputs/차트덱.pdf 16 STX-478 VERVE-102
PYTHONUTF8=1 py $S/inspect_workbook.py outputs/*.xlsx             # 정답지 구조 + 어휘 검사
```

> Windows 에서 `python`은 스토어 스텁이라 실패한다 — **`py` 런처**를 쓴다.
> 한글 출력은 cp949 로 깨지므로 **`PYTHONUTF8=1`** 을 붙인다.

---

## 절대 규칙

에이전트가 지키도록 강제된 것들. **번호마다 실제 사고 사례가 하나씩 붙어 있다.**
전문은 `skills/ir-deck-diff/SKILL.md`.

| # | 규칙 | 이 규칙이 생긴 이유 |
|---:|---|---|
| 1 | **차트덱 없이 "완료"라고 말하지 않는다** | Pfizer 재현율 46% · Lilly `olomorasib` 릴리스 0회 |
| 2 | **미언급을 소멸로 쓰지 않는다** | `danuglipron` · `pembrolizumab SC` · `STX-478` 모두 차트덱에 잔존 |
| 3 | **표에서 뽑은 단계는 좌표 검증 전에 기록하지 않는다** | `SSGJ-707` Phase 3 오독 |
| 4 | **1행 = 1사건** | `Jaypirca` 병합이 만든 가짜 `이동 −1` |
| 5 | **부정 요소를 지우지 않는다** | `EMBARK` · `KEYNOTE-937` · `LEAP-014` · HFpEF `✓-` |
| 6 | **수치를 요약으로 뭉개지 않는다** | "생존 개선" ✗ → "사망위험 51% 감소" ✓ |
| 7 | **검증하지 않은 행은 `미검증`으로 표시한다** | 검증한 척하지 않는다 |
| 8 | **회사별로 기준을 다르게 적용하지 않는다** | Merck Q1 EC 승인 4건 누락 ↔ Q2 FDA 승인은 기록 |
| 9 | **출처가 불명이면 삭제가 아니라 `출처 미확인`으로 표기한다** | v3 가 `ACHIEVE-1` 을 삭제했다가 차트덱에서 발견 |
| 9 | **출처가 불명이면 삭제가 아니라 `출처 미확인`으로 표기한다** | v3가 `ACHIEVE-1`을 삭제했다가 차트덱에서 발견 |

---

## 한계 (정직하게)

- 이 데이터는 실적발표 패키지의 **하이라이트**이며 전체 파이프라인 스냅샷이 아니다.
  진짜 `중단` 판정을 하려면 각 사 파이프라인 페이지 PDF를 분기마다 축적해야 한다.
  **현재 `중단` 판정은 한 건도 없다** — 직접 증거가 없는 것은 전부 `관찰`로 보류했다.
- **Merck Q1 차트덱 미확보.** 해당 10행은 `원문 검증 완료 (릴리스 단독)`로 표시했다.
  Merck Q2에서 릴리스 언급 0회 자산이 5건 나온 만큼 같은 규모의 누락이 남아 있을 수 있다.
- **Pfizer Q1 릴리스 미확보.** `Events_Q1`의 Pfizer 4행이 여전히 `미검증`이다.
- 자동 추출은 보조이며, **표에서 뽑은 사실은 사람이 좌표·색상 결과를 확인**하는 것을 전제로 한다.

---

## 데이터 출처

전 행이 각 사 공식 IR 자료 원문에서 추출됐고, `Sources` 시트에 URL·쪽수·`inputs/` 로컬 사본이 대응된다.

| 회사 | 확보 원문 |
|---|---|
| **Pfizer** | Q2 2025 실적 릴리스(26쪽) · 실적 차트덱(28쪽) · `danuglipron` 중단 프레스릴리스(2025-04-14) |
| **Eli Lilly** | Q1·Q2 2025 실적 릴리스 · **Q1 실적 차트덱(53쪽)** · **Q2 실적 차트덱(54쪽)** |
| **Merck** | Q1·Q2 2025 실적 릴리스(Q2는 SEC EX-99.1) · **Q2 실적 차트덱(33쪽)** |

> 이 저장소는 **문서 파싱·검증 방법론**을 다룬다. **투자 판단 자료가 아니다.**
> 모든 수치는 각 사 공개 IR 자료에서 인용했으며, 오류가 있다면 원문이 아니라 이 저장소의 책임이다.
