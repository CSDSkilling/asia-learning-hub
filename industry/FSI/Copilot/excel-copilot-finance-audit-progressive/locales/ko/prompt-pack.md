**언어:** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · **한국어**

# Excel Copilot 재무·감사 단계별 프롬프트 팩

영어 원본 [`../../prompt-pack.md`](../../prompt-pack.md)이 주요 기준 버전(primary version)입니다.

[README](./README.md), [실습](./lab.md), [강사 가이드](./instructor-guide.md)와 함께 사용하세요.

## 1. 1단계 — 통합 문서 이해(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
신입 감사 팀원을 위해 General_Ledger 테이블을 5개 항목으로 요약해 주세요. 날짜 범위, 전체 행 수, Source 및 Entity별 분석, 음수 금액이나 텍스트 형식 타임스탬프와 같은 데이터 특이 사항을 포함해 주세요.
```

## 2. 1단계 — 통합 문서 이해(후속 질문)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
이 테이블에서 비정상적인 수동 분개를 식별하는 데 도움이 되는 열과 이 통합 문서에서 참조 데이터를 담고 있는 다른 워크시트는 무엇인가요? Trainer_Answer_Key은 열거나 읽지 마세요.
```

## 3. 2단계 — 기본 편집: 강조, 필터 및 정렬(프롬프트)

- **위치:** `General_Ledger` — `Local Amount`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Local Amount에서 50,000보다 크거나 -50,000보다 작은 셀을 연한 빨간색 채우기와 진한 빨간색 글꼴로 강조해 주세요.
```

## 4. 2단계 — 기본 편집: 강조, 필터 및 정렬(후속 질문)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
테이블에 Source = Manual인 행만 표시하도록 필터를 적용하고 Local Amount 기준으로 내림차순 정렬해 주세요. 그런 다음 양수 Manual 항목 상위 3개와 금액이 가장 낮은 Manual 항목을 나열해 주세요.
```

- **상태:** 3단계 전에 필터를 지우고 `Journal ID` 정렬을 A→Z로 복원하세요.

## 5. 3단계 — 수식 플래그 및 수식 설명(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Prepared By가 Approved By와 같으면 Yes를 표시하는 Self_Approved 열과 Posting Time이 20:00 이후이면 Yes를 표시하는 Late_Posting 열을 추가해 주세요.
```

## 6. 3단계 — 수식 플래그 및 수식 설명(후속 질문 1)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Self_Approved가 Yes이고 Late_Posting이 Yes인 Manual 분개는 몇 개인가요? Journal ID, Description, Local Amount와 함께 나열해 주세요.
```

## 7. 3단계 — 수식 플래그 및 수식 설명(후속 질문 2)

- **위치:** `General_Ledger` — `Late_Posting`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Late_Posting 열의 수식을 단계별로 설명하고 Posting Time이 20:00과 같은 텍스트인 경우(예: JRN-001658) 어떤 결과가 반환되는지 확인해 주세요.
```

- **상태:** 3단계 후 필터를 지우세요.

## 8. 4단계 — 패턴 시각화: 피벗 테이블 및 차트(프롬프트)

- **위치:** `General_Ledger`; 새 워크시트에 피벗 테이블 생성
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
GeneralLedgerTable에서 새 워크시트에 피벗 테이블을 만들고, 행에는 Posting Date를 Month별로 그룹화하고 열에는 Source를 배치하며, 값에는 Count of Journal ID와 Sum of Local Amount를 모두 표시해 주세요.
```

## 9. 4단계 — 패턴 시각화: 피벗 테이블 및 차트(후속 질문)

- **위치:** 새 피벗 테이블 워크시트
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
월별 Manual 분개 건수를 보여 주는 차트를 만들고 피벗 테이블에서 가장 두드러지는 달이 어느 달인지 설명해 주세요.
```

## 10. 5단계 — 예외 항목 및 공급업체 확인(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **상태:** 5단계 전에 `General_Ledger`로 돌아가세요.

```text
비정상적으로 보이는 분개 항목을 찾아 주세요. 같은 Posting Date에 동일한 공급업체로 동일한 금액이 전기된 항목, SGD 25,000 바로 아래의 금액, 12월의 SGD 1,000 정수배(음수 포함) Manual 항목을 대상으로 각 항목이 비정상인 이유를 설명해 주세요.
```

## 11. 5단계 — 예외 항목 및 공급업체 확인(후속 질문)

- **위치:** `General_Ledger` 및 `Vendors`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Vendors 워크시트에서 각 Vendor ID를 조회하고 Dormant 상태이거나 Related Party인 공급업체와 연결된 분개 항목에 플래그를 지정해 주세요.
```

## 12. 6단계 — 상위 5개 우선순위 지정 및 검토(프롬프트)

- **위치:** `General_Ledger` 및 `Audit_Findings`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Journal ID, 금액, 비정상인 이유와 요청해야 할 증빙을 포함해 우선순위별 상위 5개 예외 항목을 요약해 주세요.
```

- **상태:** `Trainer_Answer_Key`를 열기 전에 상위 5개를 수동으로 `Audit_Findings`에 복사하세요.

## 13. 선택 확장 A — Excel에서 Python 고급 분석(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **상태:** 선택 A 전에 `General_Ledger`로 돌아가세요.

```text
Python in Excel을 사용해 GeneralLedgerTable의 Posting Time을 시간대와 Source별로 분석하고 차트로 표시한 뒤, 각 Currency의 FX Rate 일관성을 확인해 이상값에 플래그를 지정해 주세요.
```

## 14. 선택 확장 B — Expenses 중복(프롬프트)

- **위치:** `Expenses` — `ExpensesTable`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
ExpensesTable에서 중복 경비 청구와 Approver가 Employee ID와 같은 청구(자가 승인 플래그)를 찾아 주세요.
```

## 15. 선택 확장 C — 법인세 검토: Tax_Adjustments(프롬프트)

- **위치:** `Tax_Adjustments`
- **파일:** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **상태:** `05_Corporate_Tax_Computation.xlsx`는 선택 C에서만 여세요.

```text
감사 시니어 역할을 수행해 주세요. Tax_Adjustments 워크시트에서 Evidence Status가 Provided가 아닌 항목을 찾아, 아직 필요한 증빙과 해당 행을 나열해 주세요. 이는 세무 자문이 아니라 교육용 가정이라고 명시해 주세요.
```

## 16. 선택 확장 C — 법인세 검토: Review_Summary(프롬프트)

- **위치:** `Review_Summary`
- **파일:** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
감사 시니어 역할을 수행해 주세요. Review_Summary에서 각 영역의 결론과 후속 조치를 작성하고 아직 필요한 증빙을 명시해 주세요. 세무 의견을 제시하지 마세요. 이는 교육용 가정입니다.
```

- **상태:** `Tax_Computation`은 Copilot 프롬프트 없이 수동으로 추적합니다.

Copilot은 제안을 제공하고 팀이 검증합니다. 이는 감사 또는 세무 자문이 아닌 교육용 실습입니다.
