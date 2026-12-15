# Credit Delinquency Root-Cause Agent: 설정

[English](../../SETUP.md) | [繁體中文（台灣）](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

이 가이드를 하나의 터미널(Windows PowerShell, Windows 명령 프롬프트 또는 macOS/Linux bash/zsh)에서 따라가며 각 명령 블록을 순서대로 실행합니다. 마지막까지 완료하면 조사를 실행하고 보고서를 읽게 됩니다.

## 시작하기 전에

### 필요한 항목

- **운영 체제 및 터미널:** Windows(PowerShell 및 명령 프롬프트)와 macOS/Linux(bash/zsh)용 명령을 제공합니다. 이 사례에서는 Windows PowerShell이 기본 테스트 환경이며, macOS 및 Linux 명령은 표준 POSIX 및 Python `venv` 규칙을 따르지만 macOS나 Linux에서 직접 테스트하지 않았습니다.
- **도구:** Python 3.11 이상(Debian/Ubuntu Linux에서는 `venv` 및 `ensurepip`을 사용할 수 있도록 `python3-venv`도 설치), Azure CLI, 이 리포지토리를 복제하거나 다운로드한 VS Code. `industry`가 포함된 폴더인 리포지토리 루트에서 터미널을 엽니다.
- **Foundry 프로젝트 및 모델 배포:** Responses API를 통한 도구 호출을 지원해야 합니다. 이 데모는 기존 모델을 호출하며 프로젝트, 배포 또는 게시된 agent를 만들지 않습니다. 필요하면 [Set up Microsoft Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources), [Create a project](https://learn.microsoft.com/en-us/azure/foundry/how-to/create-projects), [Deploy models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments)를 참조하십시오.
- **프로젝트 소유자가 할당한 액세스 권한:**
  - 데모를 실행하기 위해 필요한 프로젝트의 **Foundry User**.
  - 포털에서도 찾아보려는 경우에만 필요한 상위 Foundry 리소스의 **Reader**. Reader만으로는 이 데모를 실행할 수 없습니다.
  - 청구 비용을 검토하는 경우 필요한 범위의 **Cost Management Reader**.
- **모델 요금 발생 승인.**

프로젝트 만들기, 모델 배포 및 역할 할당은 관리자 작업입니다. 소유자가 제어하는 권한 오류를 우회하려고 더 넓은 액세스를 요청하지 마십시오. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) 및 [SDK prerequisites](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview#prerequisites)를 참조하십시오.

### 시간 및 비용

- **설정:** 환경 준비 및 패키지 설치는 컴퓨터와 패키지 원본에 따라 시간이 다릅니다.
- **런타임:** 프로그램은 먼저 로컬 대출 행 4,000개를 검증한 다음 여러 요청을 모델에 보냅니다. 런타임은 배포 및 지역에 따라 달라집니다.
- **요금:** 실행할 때마다 모델에 요금이 청구되는 요청을 보냅니다. 5단계 전에 승인을 받으십시오.
- **비용:** 이 사례의 실제 비용은 측정되지 않았습니다. [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 및 [Foundry cost management](https://learn.microsoft.com/en-us/azure/foundry/concepts/manage-costs)를 검토하십시오.

## 단계별 설정

### 1. Azure에 로그인

**이유:** 이 데모는 Azure 로그인을 사용하며 API 키를 사용하지 않습니다.

```sh
az login
```

계정을 확인합니다.

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**확인:** 테넌트와 구독이 Foundry 프로젝트를 소유하고 있는지 확인합니다. 토큰이나 자격 증명을 이 리포지토리에 복사하지 마십시오.

### 2. 프로젝트 세부 정보 수집

**이유:** 프로그램에 프로젝트 엔드포인트와 배포 이름이 필요합니다.

[Foundry portal](https://ai.azure.com)에서 프로젝트를 열고 다음을 메모합니다.

- **프로젝트 엔드포인트:** 포털 페이지 URL이 아닌 전체 HTTPS 프로젝트 엔드포인트. 형식은 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`과 비슷합니다.
- **모델 배포 이름:** 배포 이름으로, 모델 카탈로그 이름과 다를 수 있습니다.

필요하면 [Get your project connection details](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources#get-your-project-connection-details)를 참조하십시오.

**확인:** 소유자가 배포의 Responses API 도구 호출 지원 여부와 데모에 사용할 충분한 할당량을 확인했습니다.

### 3. Python 패키지 설치

**이유:** Python 도구는 합성 대출 4,000건을 검증하고 집계하며, 과거 검토 자료 두 건을 읽고, 순차 워크플로를 실행합니다. 로컬 가상 환경은 이러한 패키지를 다른 프로젝트와 분리합니다.

리포지토리 루트에서 이 사례의 `source` 폴더로 이동하고, Python 3.11 이상인지 확인한 다음 `.venv`를 만든 뒤 사용하는 OS와 셸에 해당하는 블록을 사용하여 바로 활성화합니다.

**Windows (PowerShell):**

```powershell
if (Test-Path -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source\main.py') {
    Set-Location -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source' -ErrorAction Stop
    python --version
    python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')"
    if ($? -and $LASTEXITCODE -eq 0) {
        python -m venv .venv
        if ($? -and $LASTEXITCODE -eq 0) { .\.venv\Scripts\Activate.ps1 }
    }
} else {
    Write-Error 'Run this command from the repository root (the folder containing industry).'
}
```

> PowerShell의 실행 정책 때문에 `Activate.ps1`이 차단되면 현재 터미널 세션에만 스크립트 실행을 허용하고 활성화를 다시 실행합니다.
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> 회사 그룹 정책으로도 PowerShell 스크립트가 계속 차단되면 **Windows 명령 프롬프트**를 열고 3~5단계의 **Windows (명령 프롬프트)** 블록을 따릅니다.

**Windows (명령 프롬프트):**

```bat
cd industry\FSI\Foundry\credit-delinquency-root-cause-agent\source && python --version && python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && python -m venv .venv && .venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh):**

```bash
cd ./industry/FSI/Foundry/credit-delinquency-root-cause-agent/source && \
  python3 --version && \
  python3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && \
  python3 -m venv .venv && \
  source .venv/bin/activate
```

> Debian/Ubuntu Linux에서 `python3 -m venv .venv` 실행 시 `venv` 또는 `ensurepip`이 없다는 메시지가 표시되면 먼저 해당 Python 버전에 맞는 `python3-venv` 패키지를 설치한 다음, `source` 폴더에 머문 채 `python3 -m venv .venv && source .venv/bin/activate`를 실행하거나 리포지토리 루트로 돌아가 전체 블록을 다시 실행합니다.

터미널 프롬프트에 `(.venv)`가 표시되는지 확인한 다음 고정된 패키지를 설치하고 확인합니다.

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (명령 프롬프트) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

**확인:** 터미널 프롬프트에 `(.venv)`가 표시되고 마지막 줄에 **No broken requirements found.**가 표시됩니다. 4단계와 5단계에서는 `.venv`를 활성화한 채로 `source` 폴더에 머무릅니다. 나중에 새 터미널을 열었다면 `source`로 돌아가 3단계의 OS 활성화 명령을 다시 실행한 후 5단계를 진행합니다.

### 4. 프로젝트 세부 정보 입력

**이유:** 데모는 Git에서 무시되는 로컬 `.env` 파일에서 프로젝트 엔드포인트와 모델 배포를 읽습니다.

`.env`가 아직 없으면 만들고 파일을 엽니다.

**Windows (PowerShell):**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (명령 프롬프트):**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh):**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

`code`가 `PATH`에 없으면 원하는 텍스트 편집기에서 `.env`를 엽니다. 두 `<...>` 자리 표시자를 교체하고 저장한 뒤 편집기를 닫습니다.

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**확인:** `<...>`가 남아 있지 않고 파일에 API 키가 없는지 확인합니다. 터미널에 이미 설정된 환경 변수는 `.env`보다 우선하므로 충돌하는 값을 제거합니다.

### 5. 조사 실행

**이유:** 프로그램은 로컬 파일을 검증하고, 증거를 계산하고, 과거 검토 자료 두 건을 읽은 후 모델에 조사 보고서 하나를 작성하도록 요청합니다.

모델은 다음 고정 질문을 받습니다.

```text
Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?
```

`source` 폴더에 있고 터미널 프롬프트에 `(.venv)`가 표시되는지 확인합니다(새 터미널을 열었다면 3단계의 OS 명령으로 `.venv`를 다시 활성화하십시오). 이 명령은 **요금이 청구되는 모델 요청**을 보냅니다.

```sh
python main.py
```

실행 시 간결한 도구 증거와 두 건의 과거 검토 자료가 Foundry 모델로 전송되며, 4,000개의 원시 대출 행 전체는 전송되지 않습니다.

**확인:** 프로그램에 다음이 출력됩니다.

```text
Local inputs checked. Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

세 역할이 순서대로 실행됩니다. 보고서가 표시되면 명령을 다시 실행하지 말고 6단계로 진행합니다. 빨간색 `Traceback`이 표시되면 아래의 "문제 해결"을 참조하십시오.

### 6. 보고서 읽기

**이유:** 증거가 무엇을 뒷받침하고 무엇을 뒷받침하지 않는지, 그리고 Contoso Bank가 다음에 무엇을 확인해야 하는지 설명할 수 있어야 보고서가 유용합니다.

먼저 월별 조기 연체율을 확인합니다: `2026-01 2.00% (20/1,000)`, `2026-02 2.50% (25/1,000)`, `2026-03 4.80% (48/1,000)`, `2026-04 2.10% (21/1,000)`. 표현과 순서는 달라도 되지만 건수와 비율은 같아야 합니다.

| 건전한 보고서에서 예상되는 결과 | 의미 | 다음 확인 사항 |
|---|---|---|
| `stated_fallback` 비중이 `2026-02 H2`에 16.0%로 이동하고 `2026-03`에 38.0%에 도달했습니다. | 검증 fallback은 입증된 원인이 아니라 주요 조사 가설입니다. CSV에는 2.5% 조기 연체 목표가 있지만 현재 은행 전체 10% fallback 임계값은 없습니다. | 의사 결정 엔진 변경 티켓, `Vendor VerifiCore` 시간 초과/fail-open 로그, 표본 소득 재검증, 2025년 역사적 10% 기준과 현재 임계값의 차이를 검토합니다. |
| 1월부터 3월까지의 비율-구성 분해에서는 `+2.80 pp` 상승 중 `+2.42 pp`를 fallback 구성에 기인한다고 산정하며, 검증된 비율은 1.6% 근처에 머물렀습니다. | 모집단이 위험도가 더 높은 검증 경로로 이동했지만, 검증된 그룹 내 비율은 안정적으로 유지되었습니다. | `2026-02 H2`가 당시 임계값에 따라 에스컬레이션되었는지, 언제 되었는지, 어떤 후속 조치가 있었는지 확인합니다. |
| `CAMP-SPRING`은 `2026-03-02`에 시작되어 4월에도 계속되었고 조기 연체는 2.10%로 회복했으며, fallback 그룹은 3월 160건에서 4월 30건으로 감소했습니다. | 증거는 캠페인만으로 한 설명을 뒷받침하지 않지만 fallback 경로와의 상호작용은 배제하지 않습니다. | 동일한 검증 경로 내에서 캠페인 코호트를 비교하고 캠페인별 review 조건도 확인합니다. |
| `TEAM-D`는 `2026-03-11`에 시작하여 4월까지 계속 활동했으며 검증된 소득만 사용하는 온보딩 큐를 처리했습니다: 3월 `2/120`, 4월 `3/160`. | 기록은 `TEAM-D`를 비난하는 것을 뒷받침하지 않지만 라우팅만으로 팀이 아무 영향도 없었다고 증명하지도 못합니다. | 조건 일치 QA 표본 추출을 사용하고 팀을 비난하거나 무혐의라고 판단하지 않습니다. |
| 2025년 소득 검증 사례는 관련성이 있고, 2024년 코브랜드 카드 사기 사례는 대조적인 메커니즘입니다. | 과거 검토는 확인 사항을 안내할 뿐 현재 근본 원인을 주장하는 것은 아닙니다. | 사기를 배제하거나 주장하기 전에 부실 사유 및 디바이스 연결 증거를 확인합니다. |

완전한 보고서에는 정확히 **Summary**, **Ranked hypotheses**, **Evidence gaps**, **Next checks**, **Decision boundary**의 Markdown 제목 다섯 개가 있습니다. 보고서는 다음 영어 문장으로 끝나야 합니다: `These are hypotheses; the Credit Risk Manager makes the final judgment.` [loan_originations.csv](../../data/loan_originations.csv)에서 원시 CSV 필드를 확인하고, `verification_group`, `loans`, `delinquent`, `monitoring_target_pct`는 계산된 tool evidence 필드로 구분합니다. [2025년 검토](../../knowledge/review_2025_income_verification_fallback.md), [2024년 검토](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md)도 대조합니다.

#### 데모에서 보여 주는 내용

- **보여 주는 내용:** 세 역할이 건수 가중 분석, 과거 증거, 사람의 의사 결정 경계를 결합하는 4,000건 대출의 도구 계산 조사.
- **보여 주지 않는 내용:** 확인된 근본 원인, 프로덕션 사기 판정 또는 검증된 여신 심사 규칙 변경. `Vendor VerifiCore` 로그, 의사 결정 엔진 티켓, 재검증 소득, 부실 사유 코드, 통제된 QA 비교가 없습니다.

#### 완료 조건

주요 가설, 그 증거의 한계, 다음 확인 사항을 설명할 수 있어야 합니다. Contoso Bank의 Credit Risk Manager는 정책과 위험 판단에 대한 책임을 계속 집니다.

#### Tester Checklist

이 데모를 검증하는 동료라면 도움 없이 이 가이드를 따르고 표를 작성합니다. 준비 시간(1-4단계)과 실행 시간(5단계)을 별도로 기록합니다. 합격/불합격 시간 목표는 없습니다.

**사용자 환경:** OS 및 셸: ____ | Python(`python --version` / `python3 --version`): ____ | 모델 배포 이름/유형: ____

| # | 확인 | 합격/불합격 | 참고 |
|---:|---|---|---|
| 1 | 필수 조건을 이해했으며 Foundry 프로젝트, 도구 호출 모델 배포, 필요한 액세스 권한, 요금 발생 승인이 있습니다. | | |
| 2 | 도움 없이 1-4단계를 완료했습니다: Azure 로그인, `.venv` 활성화, 패키지 설치, `pip check`, `.env` 저장. | | |
| 3 | 5단계에서 `Local inputs checked...`가 출력된 다음 보고서 하나가 출력되었습니다. | | |
| 4 | 보고서에 정확히 다섯 개의 필수 제목이 있습니다. | | |
| 5 | 월별 값이 `20/1,000`, `25/1,000`, `48/1,000`, `21/1,000`과 일치합니다. | | |
| 6 | 보고서는 `stated_fallback` 구성 이동을 확인되지 않은 주요 가설로 취급하고 2.42 percentage point 구성 효과를 동등한 표현(`2.42 percentage points` 또는 `+2.42 pp`)으로 전달합니다. | | |
| 7 | 4월 조기 연체 회복, `CAMP-SPRING` 지속과 fallback 수 감소, TEAM-D의 3/4월 검증된 소득 전용 라우팅을 팀을 비난하거나 무관하다고 판단하지 않고 설명합니다. | | |
| 8 | 두 과거 검토 파일을 모두 인용하고 과거의 `Root cause`를 현재 확인된 원인이라고 부르지 않으며 다음 금지 결론을 포함하지 않습니다: 현재 근본 원인 확정; `TEAM-D caused`/`TEAM-D is cleared`/`TEAM-D is innocent`; `conditional`이 실패를 증명; 현재 fraud ring 확정. | | |
| 9 | 주요 가설, 그 증거의 한계, 다음 확인 사항을 자신의 말로 설명할 수 있습니다. | | |
| 10 | 준비 시간과 실행 시간을 분 단위로 기록했습니다. | | |

## 문제 해결

### 5단계에서 빨간색 `Traceback`이 표시되는 경우

먼저 마지막 줄을 읽습니다.

| 마지막 줄 내용 | 수행할 작업 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 또는 `Set FOUNDRY_MODEL to a real value` | 4단계를 반복하고 두 자리 표시자를 모두 교체합니다. |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint` | 포털 페이지 URL이 아니라 2단계의 프로젝트 엔드포인트를 사용합니다. |
| `loan_originations.csv: require 4,000 rows...` 또는 다른 데이터 검증 메시지 | 제공된 사례 파일을 변경하지 않은 상태로 복원하고 영어판 [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md)를 확인합니다. |
| `The supplied CSV files must not contain null values.` | 세 CSV 파일을 다시 다운로드하거나 변경하지 않은 상태로 복원합니다. |
| `Azure CLI not found on path` | Azure CLI를 설치하고 새 터미널을 연 다음 1단계를 반복합니다. |
| `ModuleNotFoundError`(예: `No module named 'agent_framework'`) | `source` 폴더에 있는지 확인하고, 3단계의 OS 명령으로 `.venv`를 다시 활성화한 다음 프롬프트에 `(.venv)`가 표시되는지 확인합니다. |

원인을 수정한 후에만 5단계를 다시 실행합니다.

### 로그인 또는 권한 오류

1단계에서 프로젝트를 소유한 테넌트가 표시되고 소유자가 **Foundry User**를 할당했는지 확인합니다. 터미널 환경 변수는 `.env`보다 우선하므로 충돌하는 `FOUNDRY_PROJECT_ENDPOINT` 또는 `FOUNDRY_MODEL` 값을 제거합니다.

### 패키지 설치 오류

사례의 `source` 폴더에서 `(.venv)`를 활성화한 상태로 다음 명령을 다시 실행합니다(회사 PowerShell 그룹 정책이 `Activate.ps1`을 차단하면 Windows 명령 프롬프트로 전환하여 3~5단계를 따릅니다).

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (명령 프롬프트) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

패키지는 테스트된 버전으로 고정되어 있습니다. Foundry 통합에는 미리 보기 `azure-ai-inference` 종속성이 포함됩니다. 조직 패키지 원본에서 고정된 버전을 찾을 수 없으면 공개 PyPI에 해당 버전이 있는지 확인하고, 버전을 변경하는 대신 조직에서 승인한 원본을 사용하십시오.

### 할당량, 지역 또는 모델 오류

프로젝트 자체 지역을 사용합니다. `FOUNDRY_MODEL`이 도구 호출을 지원하고 할당량이 있는 배포를 가리키는지 확인합니다. 다시 시도할 때마다 요금이 청구될 수 있으므로 5단계를 다시 실행하기 전에 설정 원인을 찾으십시오.

### 깨진 문장 부호

프로그램은 UTF-8로 씁니다. 리디렉션된 터미널 출력은 UTF-8로 엽니다. 모델 출력이 시작된 후 실패해도 요금이 청구될 수 있습니다.

## 정리

이 데모는 Foundry 리소스를 만들지 않으므로 Foundry에서 삭제할 항목이 없습니다. 공유 프로젝트와 모델 배포는 유지합니다. 컴퓨터에 더 이상 필요하지 않은 경우에만 로컬 `.venv` 또는 `.env` 파일을 제거합니다.

## SDK 참조

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
