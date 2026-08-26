# inputs/ — 분석 대상 IR 원문

**이 폴더는 읽기 전용으로 취급한다.**

PDF(실적 차트덱 · Pfizer 릴리스)는 각 사 저작물이므로 **저장소에 포함하지 않는다.**
릴리스 HTML 만 커밋되어 있다.

---

## PDF 를 다시 받으려면

받는 방법과 URL 패턴은 **[`../docs/references/IR원문-출처-카탈로그.md`](../docs/references/IR원문-출처-카탈로그.md)** 에 있다.
정답지 `Sources` 시트에도 전 문서의 원문 URL 이 기재되어 있다.

| 파일명 | 출처 |
|---|---|
| `PFE-Q2-2025-PFE-Earnings-Release-FINAL.pdf` | Pfizer Q4CDN |
| `PFE-Q2-2025-Earnings-Charts-FINAL.pdf` | Pfizer Q4CDN |
| `PFE-260414-...Danuglipron.pdf` | pfizer.com 프레스릴리스 |
| `LLY-Q1-2025-Earnings-Presentation.pdf` | `investor.lilly.com/static-files/761fadb8-b911-46d5-85b3-8bac4e054d73` |
| `LLY-Q2-2025-Earnings-Presentation.pdf` | `investor.lilly.com/static-files/b7c7e82b-e667-42ba-827c-1faecba3e4c8` |
| `MRK-Q2-2025-Earnings-Presentation.pdf` | `merck.com/wp-content/uploads/sites/124/2025/07/2Q25-Merck-Earnings-Presentation.pdf` |

---

## 받은 뒤 반드시 할 것

```bash
# 다운로드 실패로 남은 0바이트 파일 제거
# 그대로 두면 extract_pdf_text.py 가 "No /Root object!" 로 전체 중단한다
find inputs -name "*.pdf" -size -1k -print -delete

# PDF 인지 확인 (%PDF- 로 시작해야 한다)
head -c 8 inputs/<파일>.pdf
```

---

## 커밋된 파일

| 파일 | 문서 |
|---|---|
| `LLY-Q1-2025-Earnings-Release-20250501.html` | Lilly Q1 2025 실적 릴리스 |
| `LLY-Q2-2025-Earnings-Release-20250807.html` | Lilly Q2 2025 실적 릴리스 |
| `MRK-Q1-2025-Earnings-Release-20250424.html` | Merck Q1 2025 실적 릴리스 |
| `MRK-Q2-2025-Earnings-Release-SEC-EX99-1-20250729.html` | Merck Q2 2025 실적 릴리스 (SEC EX-99.1) |

> **미확보** — Pfizer Q1 2025 릴리스 · Merck Q1 2025 차트덱
