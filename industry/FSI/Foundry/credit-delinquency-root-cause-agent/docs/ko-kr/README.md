# Credit Delinquency Root-Cause Agent

[English](../../README.md) | [繁體中文（台灣）](../zh-tw/README.md) | [简体中文](../zh-cn/README.md) | [日本語](../ja-jp/README.md) | [한국어](../ko-kr/README.md)

**연체 급증에서 조사 계획까지:** 하나의 Microsoft Foundry 모델에서 실행되는 세 AI 역할이 Credit Risk Manager가 여신 심사 규칙을 변경하기 전에 무엇을 확인해야 할지 결정하도록 돕는 짧은 Python 데모입니다.

**대상:** 금융 서비스 고객에게 Microsoft Foundry를 소개하는 MTT. **형식:** 명령 하나, 보고서 하나, 프런트 엔드 없음.

> **데모 전용입니다.** 이 사례의 모든 회사, 대출, 사람, 상품, 통제 및 사건은 허구입니다. 이 보고서를 신용 결정, 여신 심사 권고, 사기 판정 또는 프로덕션 정책으로 사용하지 마십시오.

## 비즈니스 시나리오

Contoso Bank는 가상의 소매 대출 기관입니다. 이 기관의 Digital Unsecured Personal Loan 포트폴리오는 보통 월별 발생 빈티지마다 합성 대출 1,000건을 장부에 기록합니다. 이 교육 코호트에서 조기 연체란 대출이 발생 후 90일 동안 어느 시점에든 30일 이상 연체에 이른 경우(`ever_30dpd_within_90d`)를 의미합니다.

아래 네 빈티지는 `2026-08-05` 기준일까지 모두 90일 관찰 기간을 완료했습니다.

| 발생 빈티지 | 2026-01 | 2026-02 | 2026-03 | 2026-04 |
|---|---:|---:|---:|---:|
| 조기 연체 | 2.00% | 2.50% | **4.80%** | 2.10% |
| 연체 / 장부 기록 | 20 / 1,000 | 25 / 1,000 | **48 / 1,000** | 21 / 1,000 |

Credit Risk Manager는 **무엇이** 달라졌는지는 알지만 **이유**는 모릅니다. 새 `CAMP-SPRING` 유치 캠페인은 `2026-03-02`에 시작되어 4월까지 계속되었고, `TEAM-D`는 3월에 합류했으며, 소득 검증 fallback은 두 사건이 발생하기 전부터 증가하고 있었습니다. 이 데모에서 다루는 질문은 다음과 같습니다.

> Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?

| 증거 단서 | 데모의 정확한 관찰값 |
|---|---|
| fallback 표류가 먼저 시작 | `stated_fallback`는 `2026-02 H2`에 **16.0%**에 도달했으며, `CAMP-SPRING`이 처음 나타난 `2026-03-02` 및 `TEAM-D`가 처음 나타난 `2026-03-11`보다 앞섭니다. |
| 3월 구성 변화 | `stated_fallback`는 `2026-03`에 **38.0%**에 도달했고, 1월부터 3월까지의 비율-구성 분해에 따르면 `+2.80 pp` 증가 중 **+2.42 pp**는 fallback 구성에 기인합니다. |
| 경쟁 설명은 함께 움직이지 않음 | `CAMP-SPRING`은 4월에도 계속되었지만 fallback 코호트가 3월 160건에서 4월 30건으로 감소했고, `TEAM-D`는 3월 `2/120`, 4월 `3/160` 상태로 계속 활동했습니다. 포트폴리오 조기 연체는 2.10%로 회복했습니다. |

| | |
|---|---|
| **목표** | 가능한 설명의 순위를 정하고 증거에 기반한 확인 사항을 선택합니다. |
| **실행 내용** | Python 명령 하나. |
| **결과물** | 주요 가설, 경쟁 설명, 증거 공백, 다음 확인 사항이 담긴 보고서 하나. |

## 문제점과 이점

| 문제점 | 이 데모에서 보여 주는 내용 |
|---|---|
| 월별 합계는 급증을 보여 주지만 메커니즘은 보여 주지 않습니다. | 대출 수준 도구가 소득 검증 경로, 캠페인, 점수 구간 구성 및 검토 라우팅을 비교합니다. |
| 여러 조건이 거의 동시에 변경되었습니다. | 비율-구성 분해를 통해 구성 변화와 그룹 내 비율 변화를 구분합니다. |
| 과거의 유사한 사건이 팀의 편향을 만들 수 있습니다. | 두 건의 과거 검토가 확인 방향을 제시하지만, 과거의 근본 원인을 현재 증거처럼 취급하지는 않습니다. |
| 설득력 있는 주장이 관찰 내용을 결정으로 바꿀 수 있습니다. | 최종 보고서는 정책을 변경하거나 팀을 비난하는 대신 가설, 증거의 한계 및 사람이 맡은 책임을 명시합니다. |

## 데모 작동 방식

명령 하나를 실행합니다. 그러면 세 역할이 차례대로 작업하고 각자의 결과를 다음 역할에 전달합니다.

| 출력에 표시되는 역할 | 수행 작업 |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | 4,000개의 대출 행을 모두 검증하고 집계하며, 정확한 빈티지, 검증, 캠페인 및 검토 팀 증거를 계산합니다. |
| **Past-case reviewer** (`KnowledgeAgent`) | 관련 소득 검증 검토 자료 한 건과 대조적인 코브랜드 카드 사기 검토 자료 한 건을 읽고, 각 자료가 적용되는 또는 적용되지 않는 이유를 설명합니다. |
| **Report writer** (`ReportAgent`) | 증거를 결합하고 설명의 순위를 정하며 증거 공백을 나열하고 확인 사항을 제안합니다. |

Python 도구가 숫자를 계산하고 검증하므로 모델이 원시 행에서 수치를 추론하지 않습니다. Microsoft Agent Framework는 간결한 JSON 증거 패키지를 `DataAnalysisAgent`에서 `KnowledgeAgent`로, 다시 `ReportAgent`로 전달합니다. 도구 출력과 두 건의 과거 검토 자료는 Foundry 모델로 전송되므로 로컬 컴퓨터에만 유지되지 않습니다. 세 역할 모두 기존의 동일한 Microsoft Foundry 모델 배포를 사용합니다.

이 데모는 Foundry에 agent, 프로젝트, 배포, API, 데이터베이스 또는 프런트 엔드를 만들지 않습니다.

## 핵심 요약 및 설명 포인트

- **탐지에서 조사로:** 대시보드 또는 Copilot 검토는 연체 변동을 보여 줄 수 있습니다. 이 데모는 왜 변동했는지와 팀이 다음에 무엇을 확인해야 하는지 묻습니다.
- **도구는 계산하고 agent는 설명합니다:** 정확한 건수와 비율은 Python에서 가져옵니다. 모델은 증거를 읽기 쉬운 조사 내용으로 바꿉니다.
- **판결이 아니라 가설:** 보고서는 설명의 순위를 정하고 아직 빠진 내용을 기록합니다. 이는 모두 가설이며 Credit Risk Manager가 최종 판단을 내립니다.
- **현실적인 규모, 작은 컨텍스트:** CSV에는 합성 대출 4,000건이 있지만 모델은 수천 개의 원시 행이 아니라 간결하게 집계된 증거를 받습니다.

## 데모 시작

> **다음 단계:** [SETUP.md](SETUP.md)를 열고 처음부터 끝까지 진행합니다. 로그인하고, 기존 Foundry 프로젝트를 구성하고, 조사를 실행하고, 보고서를 해석하게 됩니다.

Python 3.11 이상, Azure CLI, Responses API를 통한 도구 호출을 지원하는 모델 배포가 있는 Foundry 프로젝트가 필요합니다(Windows PowerShell/CMD 또는 macOS/Linux bash/zsh). **모델 요청에는 요금이 부과됩니다.**

## 데이터 및 관련 자료

모든 레코드는 허구입니다. 이 데모는 전 세계용 교육 시나리오를 사용하며 실제 Contoso Bank 또는 규제 기준을 설명하지 않습니다.

| 파일 | 내용 |
|---|---|
| [loan_originations.csv](../../data/loan_originations.csv) | 네 개 월별 빈티지에 걸친 합성 장부 기록 대출 4,000건 |
| [portfolio_monthly_summary.csv](../../data/portfolio_monthly_summary.csv) | 대상 포트폴리오와 배경 비교용 상품 세 개를 아우르는 월별 행 16개 |
| [risk_monitoring_metrics.csv](../../data/risk_monitoring_metrics.csv) | 목표, 공급업체 레이블 및 위험 등급을 포함한 월별 위험 행 16개 |
| [Income-verification review](../../knowledge/review_2025_income_verification_fallback.md) | 검증 시간 초과 및 fail-open 경로에 관한 관련 2025년 과거 사례 |
| [Co-brand card fraud review](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | 합성 신원 사기 조직에 관한 대조적인 2024년 사례 |

**데이터 사전:** [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md)는 영어판으로만 제공되며, 모든 필드, 고정 건수 표, 공개 규모 참조, 검증 확인 및 증거 경계를 정의합니다.

## 부록: Microsoft Learn 연계

**과정:** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn 모듈 | 이 데모에 적용된 내용 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | Foundry에 연결하고 로컬 검증 및 문서 읽기 함수를 agent 도구로 노출합니다 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | 분석, 과거 사례 검토, 보고 순으로 [순차 오케스트레이션](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/5-use-sequential-orchestration)을 적용합니다 |

이는 해당 목표를 산업에 맞게 확장한 것이며 공식 랩을 대체하지 않습니다. agent는 기존 모델 배포를 대상으로 로컬에서 실행됩니다.
