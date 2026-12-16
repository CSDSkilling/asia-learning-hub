# 매장 매출 원인 분석 에이전트: 설정 가이드

[English](../../SETUP.md) | [繁體中文](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

이 가이드는 하나의 터미널(Windows PowerShell, Windows 명령 프롬프트 또는 macOS/Linux bash/zsh)에서 각 명령어 블록을 순서대로 실행하도록 구성되어 있습니다. 실행을 마치면 Markdown 형식의 조사 보고서 1건이 출력됩니다.

## 시작하기 전에

### 사전 준비 사항

- **운영 체제 및 터미널:** Windows(PowerShell 및 명령 프롬프트)와 macOS/Linux(bash/zsh)용 명령을 제공합니다. 이 데모에서는 Windows PowerShell을 주 테스트 환경으로 사용합니다. macOS와 Linux 명령은 표준 POSIX 및 Python `venv` 관례를 따르지만 macOS 또는 Linux에서 실제로 테스트하지 않았습니다.
- **도구:** Python 3.11 이상(Debian/Ubuntu Linux에서는 `venv`와 `ensurepip`을 사용할 수 있도록 `python3-venv`도 설치), Azure CLI, 그리고 이 리포지토리를 클론하거나 다운로드한 VS Code가 필요합니다. 리포지토리 루트(`asia-learning-hub` 폴더)에서 터미널을 열어 모든 단계를 진행하세요.
- **Foundry 프로젝트 및 모델 배포:** Responses API를 통한 도구 호출(tool calling)을 지원하는 기존 프로젝트와 모델 배포가 필요합니다. 이 데모는 프로젝트, 에이전트, 배포 또는 벡터 스토어를 새로 생성하지 않습니다.
- **권한:**
  - 모델 워크플로를 실행하기 위한 Foundry 프로젝트의 **Foundry User** 역할.
  - 포털에서 상위 Foundry 리소스를 조회해야 하는 경우에만 상위 리소스의 **Reader** 역할. Reader 역할만으로는 이 데모를 실행할 수 없습니다.
- **모델 사용 요금 발생에 대한 사전 승인.**

프로젝트 생성, 모델 배포, 역할 할당은 관리자 작업입니다. 이 실습만을 위해 과도한 권한을 요청하지 말고, 프로젝트 소유자에게 배포 상태와 할당량(quota)을 확인해 달라고 요청하세요.

### 소요 시간 및 비용

- **준비 시간:** 패키지 설치 시간은 PC 사양과 패키지 캐시 상태에 따라 달라집니다.
- **데모 진행:** 설정 완료 후 보고서 설명까지 포함해 약 10~15분이 걸립니다. 모델 실행 시간은 배포 환경에 따라 더 길어질 수 있습니다.
- **과금:** 1회 실행 시 모델에 여러 건의 요청을 보내므로 모델 사용 요금이 발생합니다. 5단계를 실행하기 전에 프로젝트 소유자의 승인을 받으세요.
- **요금 안내:** [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 및 해당 모델 공급자의 요금 페이지를 참고하세요.

## 단계별 설정

### 1. Azure에 로그인

**이유:** Azure 로그인 인증을 사용하므로 API 키를 별도로 저장하지 않습니다.

```sh
az login
```

로그인이 완료되면 계정을 확인합니다.

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**확인:** 표시된 테넌트와 구독이 Foundry 프로젝트를 소유하고 있어야 합니다. 토큰이나 자격 증명을 리포지토리에 복사하지 마세요.

### 2. 프로젝트 정보 확인

[Foundry portal](https://ai.azure.com)에서 프로젝트를 열고 다음 두 값을 메모합니다.

- **프로젝트 엔드포인트:** 포털 페이지 URL이 아니라 프로젝트의 전체 HTTPS 주소입니다. 형식은 다음과 같습니다.
  `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`
- **모델 배포 이름:** 카탈로그 모델 이름과 다를 수 있으므로 실제 배포 이름을 확인합니다.

**확인:** 프로젝트 소유자에게 해당 배포가 도구 호출을 지원하고 데모 실행에 충분한 용량이 있는지 확인하세요.

### 3. Python 패키지 설치

리포지토리 루트에서 이 사례의 `source` 폴더로 이동하고 Python 3.11 이상인지 확인한 다음 `.venv`를 만든 뒤 사용 중인 OS와 셸에 맞는 블록으로 바로 활성화합니다.

**Windows (PowerShell):**

```powershell
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> PowerShell 실행 정책 때문에 `Activate.ps1`이 차단되면 먼저 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`를 실행한 다음 `.\.venv\Scripts\Activate.ps1`을 다시 실행하세요. 그래도 그룹 정책 때문에 차단되면 Windows 명령 프롬프트를 사용하여 3~5단계를 완료하세요.

**Windows (Command Prompt):**

```bat
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh):**

```bash
cd "industry/Retail/Foundry/Store Sales Root Cause Agent/source"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

> Debian/Ubuntu Linux에서 `venv` 또는 `ensurepip`이 없으면 먼저 `python3-venv`를 설치하세요.

터미널 프롬프트에 `(.venv)`가 표시되는지 확인한 다음 고정된 패키지를 설치합니다.

```sh
python -m pip install -r requirements.txt
```

**확인:** 터미널 프롬프트에 `(.venv)`가 표시되고 패키지 설치가 오류 없이 완료됩니다. 4단계와 5단계에서는 `.venv`를 활성화한 상태로 `source` 폴더에 머무르세요(나중에 새 터미널을 열었다면 먼저 `source`로 돌아가 3단계의 해당 OS 명령으로 `.venv`를 다시 활성화합니다).

### 4. 프로젝트 정보 입력

이 데모는 로컬 `.env` 파일에서 프로젝트 엔드포인트와 모델 배포 이름을 읽습니다. 이 파일은 Git에서 무시(ignored)됩니다.

**Windows (PowerShell):**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (Command Prompt):**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh):**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

`code`를 사용할 수 없으면 선호하는 텍스트 편집기로 `.env`를 여세요.

`<...>` 플레이스홀더를 2단계에서 확인한 실제 값으로 모두 교체합니다.

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**확인:** `<...>` 표시가 남아 있지 않고 `.env`에 API 키가 포함되지 않았는지 확인합니다. 터미널 환경 변수는 `.env`보다 우선 적용되므로 충돌하는 변수가 있다면 제거하세요.

### 5. 조사 실행

> **출력 언어 안내:** 프로그램의 콘솔 출력과 생성되는 조사 보고서는 모두 **영어(English)**로 출력됩니다.

프로그램은 다음의 고정된 질문 1건을 실행합니다.

```text
Why did Footwear net sales at Juniper Lane's Riverside store drop sharply
in 2025-W20 and stay well below target through 2025-W22, and what should
operations verify before transferring stock to Riverside or adding Riverside
to the Footwear Refresh promotion?
```

아래 명령어는 **과금되는 요청을 모델에 전송합니다**.

계산된 일일 근거, 선택된 매장 피드백, 두 건의 과거 검토 본문은 설정된 Foundry deployment로 전송됩니다. 제공된 사례 파일만 사용하고 실제 고객 또는 직원 데이터로 교체하지 마세요.

`source` 폴더에 있고 터미널 프롬프트에 `(.venv)`가 표시되는지 확인하세요(새 터미널을 열었다면 3단계의 해당 OS 명령으로 `.venv`를 다시 활성화합니다).

```sh
python main.py
```

보고서가 완료될 때까지 기다리세요. 모델 배포에 따라 한 번 실행하는 데 약 2~3분이 걸릴 수 있습니다. 실제 오류가 없다면 중단한 뒤 다시 실행하지 마세요.
기다리는 동안 해당 언어 README의 60초 발표용 스토리를 사용해 비즈니스 질문과 세 역할을 설명하세요.

모델을 호출하기 전에 프로그램이 전체 2,424개 레코드를 검증한 뒤 아래와 같은 배너를 출력합니다.

```text
Local inputs checked (2,240 style x size-group records reconciled to weekly
totals for W19-W22). Riverside large/wide stockout share:
2025-W19=0.0%, 2025-W20=67.1%, 2025-W21=32.9%, 2025-W22=70.0%.
Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

대형/와이드 사이즈 결품 비율은 **주당 영업 시작 시점 70개 슬롯**(스타일 5개 × 사이즈 그룹 2개 × 7일)을 분모로 사용합니다. 예를 들어 W20에는 70개 중 47개가 재고 0으로 시작했습니다. 이는 재고 원장의 가용성 관찰치이며 고객 미충족 수요를 직접 측정한 비율은 아닙니다.

`Footwear Refresh`는 20% 프로모션으로 W19~W24 동안 Metro North의 Harbor Central과 Pine Street에만 적용됩니다. Riverside는 Coastal East에 있으며 현재 대상이 아닙니다.

모델 작업이 끝나면 보고서 1건이 출력됩니다. 표현만 다르게 얻으려고 명령어를 반복 실행하지 말고, 동일한 근거 기준으로 보고서를 평가하세요.

### 6. 보고서 읽기

이 데모는 입증된 근본 원인을 단정하지 않습니다. 유용한 보고서에는 **Summary**(요약), **Ranked hypotheses**(우선순위 가설), **Evidence gaps**(근거 공백), **Next checks**(다음 확인 항목), **Who decides**(의사결정 주체)의 다섯 가지 영문 섹션이 포함됩니다.

| 예상 소견 | 중요한 이유 | 다음에 확인할 사항 |
|---|---|---|
| W20 매출 하락은 주로 판매 수량 감소 때문임 | 평균 판매 단가는 약 `$42` 수준을 유지한 반면, 판매 켤레 수가 W19의 1,234켤레에서 W20의 860켤레로 감소함 | 대형·와이드 사이즈 결품 패턴을 판매 기회손실 및 실물 재고 실사 자료와 비교 |
| 화/금요일 풋웨어 입고가 일부 입고 또는 미입고된 뒤 대형·와이드 사이즈 그룹의 결품이 발생함 | W19에는 사이즈 가용성이 양호했으며 이후 입고 이벤트가 W20·W22 결품과 일치하지만, 일부 전후 비교는 같은 방향으로 움직이지 않음 | 스타일·사이즈 그룹별 물류센터(DC) 피킹 명세서와 매장 진열대/창고 실물 재고 수량 확인 |
| W21에 일부 회복되었으나 금액 반등 전체를 수량만으로 설명할 수 없음 | W20 단가 기준으로 추가 판매된 62켤레는 W20~W21 반등액 `$6,277`의 약 42%만 설명하며, 나머지는 미확인 단가·믹스 상승분임 | SKU 믹스, 가격 변동, 할인 기록 확인 |
| `Footwear Refresh` 미적용은 배경 맥락이 될 수 있으나 급락의 증거는 아님 | Riverside는 한 번도 해당 프로모션 대상이 아니었다. 같은 Coastal East의 비대상 Hillcrest도 대형/와이드 결품은 0건이지만 목표 달성률이 95.0%／91.4%／84.9%／84.0%로 낮아졌고, 대상 매장 Harbor Central은 W21에 79.8%까지 내려갔다. 비교군 근거는 양방향이다. | 먼저 재고 가용성을 정상화한 뒤 통제된 방식으로 Riverside를 대상에 추가할지 평가 |
| 매장 방문객 수와 신규 부문 담당자는 핵심 원인으로 뒷받침되지 않음 | Riverside 매장의 부진은 풋웨어 카테고리에 국한되며, `DL-03`은 화~목요일 매출이 이미 약해진 뒤인 W20 금요일부터 근무를 시작함 | 유사한 재고 조건끼리 비교하고 관찰 데이터의 한계를 명확히 유지 |
| W19~W22 마진율 하락은 아직 원인이 규명되지 않음 | 매출총이익률이 45.8%에서 38.5%로 하락했지만, 제공된 파일에는 원가·운임·긴급배송·로스·SKU 믹스 세부 내역이 없음 | 마진 개선 조치를 제안하기 전에 원가·운임·로스·믹스 마진 브리지를 먼저 작성 |

실제 문구와 순위는 실행할 때마다 달라질 수 있습니다. 이 표는 **확정적인 로컬 데이터를 바탕으로 한 승인 기준**이지, 문장까지 그대로 보장되는 대본이 아닙니다. 위 실행 시간은 이전 실측치이며 deployment와 최종 prompt 수정에 따라 달라질 수 있습니다.

### 데모가 보여 주는 것과 보여 주지 않는 것

- **보여 주는 것:** 결정론적 데이터 검증과 근거 기반의 출발점을 만들어 내는 재현 가능한 3역할 조사 흐름.
- **보여 주지 않는 것:** 확정된 근본 원인, 자동 재고 이동, Riverside의 프로모션 대상 추가 승인, 또는 인사 결정. 관찰 데이터는 통제된 실험이 아닙니다.

### 완료 기준

대형·와이드 사이즈 재고 가용성이라는 최우선 가설, 해당 가설의 한계, 그리고 다음 검증 단계를 스스로 설명할 수 있으면 완료입니다. 최종 운영 의사결정은 지역 운영 책임자가 내립니다.

## 테스터 체크리스트

다른 팀원이 실습을 재현 검증할 때 사용하세요. 사용한 환경과 정확한 모델 배포 이름을 기록합니다.

**환경:** OS 및 셸: ____ | Python 버전(`python --version` / `python3 --version`): ____ | 모델 배포: ____

| # | 점검 항목 | 통과/실패 | 비고 |
|---|---|---|---|
| 1 | '시작하기 전에' 안내가 명확했으며 발표자가 프로젝트, 모델 배포, 권한, 비용 승인을 모두 준비했다. | | |
| 2 | 1~4단계를 도움 없이 완료했다(`.venv` 활성화, 패키지 설치, 플레이스홀더가 없는 `.env` 작성 포함). | | |
| 3 | 5단계에서 모델 워크플로 실행 전에 로컬 입력 대조 배너가 출력되었다. | | |
| 4 | 보고서에 필수 5개 섹션이 모두 포함되어 있다. | | |
| 5 | W19~W22 Riverside 매장 풋웨어 매출이 `$51,862`, `$36,161`, `$42,438`, `$35,309`와 일치한다. | | |
| 6 | 보고서가 대형·와이드 사이즈 결품 패턴과 입고 이벤트를 재고 가용성 가설과 연결해 설명한다. | | |
| 7 | W21의 62켤레 수량 기여분과 Riverside의 미확인 평균 단가·믹스 변화분을 구분하고 동종 매장 차이도 설명한다. | | |
| 8 | 보고서가 확정된 원인을 단정하거나 `DL-03`을 비난하거나 `Footwear Refresh`를 증거로 취급하지 않는다. | | |
| 9 | CSV 파일, 컬럼명, 과거 보고서 섹션 인용이 제공된 데이터와 일치한다. | | |
| 10 | 최우선 가설, 그 한계, 다음 확인 항목을 자신의 말로 설명할 수 있다. | | |

## 문제 해결

### 5단계에서 빨간색 `Traceback` 오류가 발생한 경우

먼저 마지막 줄을 확인하세요.

| 마지막 줄 메시지 | 조치 방법 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 또는 `Set FOUNDRY_MODEL to a real value` | 4단계를 다시 수행하여 두 플레이스홀더를 모두 실제 값으로 교체하세요. |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint on services.ai.azure.com.` | 포털 페이지나 다른 host가 아니라 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>` 형식의 프로젝트 엔드포인트를 사용하세요. |
| `Timed out waiting for Azure CLI` | 프로그램은 Azure CLI가 token을 반환할 때까지 최대 30초 동안 기다립니다. 먼저 `az account get-access-token --resource https://ai.azure.com --query expiresOn -o tsv`를 한 번 실행하여 로그인 상태와 지연을 확인하세요. 이 명령이 즉시 성공할 때까지 모델 워크플로를 다시 실행하지 마세요. |
| `Azure CLI not found on path` 또는 Azure 자격 증명 오류 발생 | Azure CLI를 설치한 뒤 다시 로그인하고 올바른 구독과 테넌트인지 확인하세요. |
| `ModuleNotFoundError`(예: `No module named 'agent_framework'`) | `source` 폴더에 있는지 확인하고 3단계의 해당 OS 명령으로 `.venv`를 다시 활성화한 다음 프롬프트에 `(.venv)`가 표시되는지 확인하세요. |
| 데이터 검증 메시지에 특정 CSV 이름이나 행 불일치가 표시됨 | 제공된 CSV를 수정하지 마세요. 케이스를 다시 다운로드하거나, 다른 파일을 덮어쓰지 않도록 Git에서 해당 파일만 복원하세요. |

### 로그인, 권한 또는 할당량 오류

로그인한 테넌트가 해당 프로젝트를 소유하고 있는지, 소유자가 **Foundry User** 역할을 부여했는지 확인하세요. 게시된 에이전트 엔드포인트 역할은 프로젝트 접근 권한을 대체하지 못합니다. 제한(throttling)이나 할당량 오류가 발생하면 즉시 중단하고 프로젝트 소유자에게 문의하세요. 재시도할 때마다 비용이 발생합니다.

### 패키지 설치 오류

`source` 폴더에 있고 `(.venv)`가 활성화된 상태에서 다음 명령어를 실행하세요. PowerShell 그룹 정책 때문에 `Activate.ps1`이 차단되면 Windows 명령 프롬프트로 전환하여 3~5단계를 완료하세요.

```sh
python -m pip install -r requirements.txt
```

패키지는 검증된 버전으로 고정되어 있습니다. 조직 정책으로 패키지 소스가 차단된 경우 데모용 패키지 버전을 임의로 바꾸지 말고 패키지 관리자에게 문의하세요.

### 문장 부호나 문자가 깨지는 경우

프로그램은 UTF-8로 출력합니다. 리디렉션한 출력이 깨져 보이면 UTF-8 인코딩으로 여세요.

## 정리

이 데모는 Foundry 리소스를 생성하지 않으므로 삭제할 클라우드 에이전트나 벡터 스토어가 없습니다. 공유 프로젝트와 모델 배포는 그대로 유지하세요. 로컬 `.venv`와 `.env`는 `source` 폴더에 남아 있으며 Git에서 무시됩니다. 발표자가 더 이상 사용하지 않을 때만 이 로컬 파일들을 삭제하세요.

## SDK 참고 자료

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
