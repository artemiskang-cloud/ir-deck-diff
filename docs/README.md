# docs — 문서 지도

**사람이 읽는 문서.** 에이전트가 실행하는 절차는 `skills/ir-deck-diff/` 에 있다.

---

## 무엇부터 볼까

| 상황 | 문서 |
|---|---|
| **처음 시작한다** | [`IR-Deck-Diff-작업지침서.md`](IR-Deck-Diff-작업지침서.md) — STEP 0–7 전체 절차 |
| **원문을 받아와야 한다** | [`references/IR원문-출처-카탈로그.md`](references/IR원문-출처-카탈로그.md) — 회사별 URL 패턴과 탐색 방법 |
| **차트덱을 열었다** | [`references/차트덱-슬라이드-지도.md`](references/차트덱-슬라이드-지도.md) — 어느 슬라이드에 무엇이 있나, 좌표·색상 규격 |
| **처음 보는 회사다** | [`../skills/ir-deck-diff/references/company-profiles.md`](../skills/ir-deck-diff/references/company-profiles.md) — 신규 회사 등록 절차 |
| **이전 채점 근거가 궁금하다** | [`lly_mrk_2025q1-q2_검증리포트.md`](lly_mrk_2025q1-q2_검증리포트.md) — Lilly·Merck 원문 대조 결과 |
| **누가 언제 무엇을 바꿨나** | [`../worklogs/`](../worklogs/) — 작업일지 |
| **프로젝트 규칙** | [`../CLAUDE.md`](../CLAUDE.md) — 실행 환경 · 절대 규칙 · 함정 |

---

## 전체 목록

```
docs/
├─ README.md                          이 문서
├─ IR-Deck-Diff-작업지침서.md          전체 절차 · 함정 · 체크리스트
├─ lly_mrk_2025q1-q2_검증리포트.md      Lilly · Merck 채점 결과 (v3 → v4)
└─ references/
   ├─ IR원문-출처-카탈로그.md           회사별 원문 URL 패턴 · 탐색 방법 · 확보 현황
   └─ 차트덱-슬라이드-지도.md           회사별 덱 구조 · 좌표 · 색상 코드
```

---

## 문서 성격

| 구분 | 갱신 시점 | 성격 |
|---|---|---|
| 작업지침서 | 절차가 바뀔 때 | **규범** — 이렇게 해야 한다 |
| `references/` | 새 회사·분기를 다룰 때 | **사실** — 이 회사는 이렇게 생겼다 |
| 검증 리포트 | 채점할 때마다 신규 | **기록** — 이번에 무엇이 틀렸나 |
| `worklogs/` | 작업할 때마다 신규 | **기록** — 무엇을 왜 바꿨나 |

`references/` 는 다음 분기에 그대로 재사용된다. **새로 알아낸 URL 패턴·슬라이드 위치·좌표는 여기에 누적한다.**

---

## 어디에 쓸지 헷갈릴 때

| 내용 | 위치 |
|---|---|
| 절차·규칙 변경 | `skills/ir-deck-diff/SKILL.md` (본체) + 작업지침서 |
| 새로 걸린 함정 | `skills/ir-deck-diff/references/pitfalls.md` |
| 열·어휘 규격 | `skills/ir-deck-diff/references/schema.md` |
| 회사별 문서 위치·구조 | `skills/ir-deck-diff/references/company-profiles.md` (**단일 출처**) |
| 위 내용의 사람용 해설 | `docs/references/` ← **이 폴더** |
| 이번 작업에서 무엇을 바꿨나 | `worklogs/` + 엑셀 `개정이력_v{n}` 시트 |

> **스크립트는 `skills/ir-deck-diff/scripts/` 한 곳에만 둔다.** 사본이 갈라지면 어느 게 진짜인지 알 수 없다.
