---
title: "빌린 컴퓨트에 리모컨이 달리는 순간"
excerpt: "미국이 AI 칩에 추적과 원격 정지 기능을 넣는 규칙을 검토한다는 보도가 나왔습니다. 구글에서는 컴퓨트 배분 권력이 한 사람에게 모였고, 미스트랄 5 플래시는 오픈웨이트 최고 점수를 받았습니다. 컴퓨트를 둘러싼 질문이 가격에서 스위치의 위치로 옮겨가는 세 겹을 짚었습니다."
seo_title: "빌린 컴퓨트에 리모컨이 달리는 순간 | 오늘의 AI 뉴스"
seo_description: "AI 칩 원격 무력화 규칙 검토, 구글 컴퓨트 통제권 편중, 미스트랄 5 플래시 오픈웨이트 1위, 에이전트 형식 검증까지. HuggingNews 다이제스트 10건으로 읽는 컴퓨트 지배권의 이동."
date: 2026-12-18
last_modified_at: 2026-12-18
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - gpu-infrastructure
  - sovereign-ai
  - ai-governance
  - open-weight-models
  - agent-security
  - audit-log
  - paxis
categories:
  - news
audiobook: "https://drive.google.com/file/d/1tb4Mfe23HWZ38PAUNuGO9WY2vvg8GcSS/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

GPU를 직접 사지 않고도 대규모 연산을 쓰게 된 이유는 클라우드라는 데서 시작됩니다. 빌린 장비는 늘 남의 것이었지만 이제 장비 안에 원격 정지 기능을 넣자는 논의가 규제안으로 올라왔습니다. 미국 상무장관 Howard Lutnick은 AI 칩에 GPS와 비슷한 추적 소프트웨어를 탑재하는 규칙을 개발 중이라고 알렸습니다. 보도에 따르면 이 소프트웨어는 칩이 중국에 도달했을 때 칩을 무력화하는 방식으로 동작합니다. 규칙은 아직 개발 단계이고 세부 조건은 확인되지 않았습니다. 오늘 아침 다이제스트의 열 건을 겹쳐 보면, 컴퓨트를 둘러싼 질문이 가격과 성능에서 통제권의 행방을 묻는 쪽으로 기울었습니다.

## 칩과 데이터가 같은 심문을 받는 자리

하드웨어에 국경 논리가 들어오는 흐름은 데이터 쪽에서도 보입니다. 학습 데이터 공급업체인 Mercor의 Brendan Foody CEO는 자사가 미국 프론티어 모델의 reasoning traces를 중국 연구실들에 판매했다는 의혹을 부인했습니다. 이번 달 관련 판매를 중단한다고도 밝혔습니다. 의혹의 사실 여부는 확인되지 않았습니다. 다만 판매 중단을 함께 발표했다는 사실에서, 이 주제가 안보 언어로 다루어지기 시작했다는 읽기가 나옵니다.

칩은 이동을 막고 데이터는 흐름을 끊습니다. 두 사안 모두 무언가가 어느 나라에 닿았는지를 문서로 남기려 합니다. 인프라를 조달하는 조직의 계약서가 길어지는 이유는 여기에 있습니다. 성능표만 비교하던 시대를 지나, 이제 공급 경로와 데이터 출처를 함께 적어야 합니다.

조달 담당자에게 남는 질문은 구체적입니다. 이 칩은 어느 공장에서 나왔고 어느 경로로 들어왔는지, 추적 기능의 적용 여부를 계약서에 적었는지를 물어 봐야 합니다. 학습 데이터를 쓸 때는 출처와 접근 권한, 국경 넘기 조건을 같은 줄에 적어야 합니다. 요구 사항이 늘어나면 일정은 미뤄집니다. 미룬 일정은 다시 벤더에 대한 의존으로 돌아갑니다. 공급 경로를 관리하는 일은 이제 구매 부서만의 일이 아닙니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/compute-with-a-remote-control/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 한 사람이 쥔 컴퓨트

Sergey Brin이 Google의 AI 컴퓨팅 자원 배분 통제권을 사실상 장악했다는 보도가 나왔습니다. 이 변화는 핵심 연구진들의 이탈을 촉발한 것으로 전해졌습니다. 칩 안에 추적 기능을 넣자는 규제 논의와 동시에, 한 사람이 한 회사의 컴퓨트 배분권을 쥐었다는 기사가 보도됐습니다.

핵심 연구진의 이탈이 컴퓨트 배분에서 비롯됐다는 보도는, 자원 문제가 곧 사람 문제가 된다는 점을 보여줍니다. 대체 인력을 채우는 데는 시간이 걸리고, 새로 온 연구자에게는 쿼터 구조를 설명하는 것부터 시작해야 합니다. 배분 권한의 이동이 조직의 지식 손실로 이어지는 통로입니다. 규모가 큰 실험실일수록 이 통로를 미리 조여 두어야 합니다.

클러스터가 커지면 GPU 배분은 기술 운영이 아니라 권한 행사로 바뀝니다. 누가 얼마의 장비를 갖는가보다, 배분을 바꿀 때 근거가 기록으로 남는지가 조직의 상태를 드러냅니다. 공유 클러스터를 쓰는 조직이라면, 쿼터 변경 이력과 승인 주기를 남기는 일부터 점검할 일입니다.

이 긴장은 조용히 풀리지 않습니다. 한 팀의 학습 잡이 다른 팀의 서빙을 밀어내는 순간, 쿼터는 기술적 세부값이 아니라 조직 안의 합의가 됩니다. 배분을 미리 잘라 두는 방식, 전용 용량을 두는 방식, 네임스페이스 단위로 격리하는 방식이 대안으로 거론됩니다. 방식은 여러 가지여도 필요한 조건은 하나입니다. 누가 무엇을 언제 뺏고 주었는지가 로그로 남아야 합니다.

## 가중치를 열어 둔 쪽

Mistral 5 Flash가 Artificial Analysis Intelligence Index에서 40점을 기록했습니다. 중국 외부에서 개발된 오픈웨이트 모델 가운데 가장 높은 점수입니다. 40점이 높은 값인지 낮은 값인지는 벤치마크의 문법에 따라 달라집니다. 다만 공개된 가중치로 만든 모델이 흐름 한가운데로 들어왔다는 사실은 무시하기 어렵습니다.

하드웨어 쪽에서는 통제 기능이 강화됩니다. 모델 쪽에서는 가중치가 열립니다. 정반대처럼 보이는 이 두 움직임이 마지막에 같은 질문으로 모입니다. 내 장비에 올릴 수 있는가가 관건입니다. 오픈웨이트 선택지가 넓어지면 조직은 모델을 고르는 자리에서 모델을 올릴 장비를 고르는 자리로 옮길 수 있습니다. 특정 벤더의 칩과 API에 함께 묶인 구성은 반대편에 놓입니다. 규칙이 바뀌는 순간 설명할 카드가 하나 줄어듭니다.

공개 가중치를 자기 장비에 올리는 일은 파일을 내려받는 것만으로 끝나지 않습니다. 서빙 스택과 양자화 방식, 버전 관리, 실패했을 때의 롤백 경로까지 같이 안고 들어옵니다. 평가를 어떤 기준으로 할지, 모델을 어떤 조건에서 교체할지를 미리 적어 두지 않으면 교체는 자유롭지 않고 위험해집니다. 오픈웨이트의 장점은 교체할 수 있다는 데 있습니다. 대가는 관리 비용입니다. 두 가지를 함께 적는 편이 정확합니다.

## 에이전트가 만든 것의 검증 비용

Axiom은 AI 에이전트 swarm을 활용해 1,100만 줄이 넘는 기계 검증된 Lean 코드를 생성했습니다. OpenSSL의 TLS 1.3 클라이언트 형식 검증을 한 달 미만 만에 마쳤습니다. 형식 검증은 증명이라는 가장 강한 형태로 코드를 남기는 방식입니다. 에이전트가 쓴 코드를 사람이 읽는 대신, 기계가 반박할 수 없는 논리로 확인하는 경로입니다.

형식 검증은 한 번 통과한 뒤 끝나지 않습니다. 코드가 바뀌면 증명도 다시 서야 하고 의존 라이브러리의 버전이 올라가면 이전의 증명은 효력을 잃습니다. 에이전트가 코드를 매일 바꾸는 조직에서는 증명이 일회성 검토가 아니라 파이프라인의 일부가 됩니다. 어떤 커밋에서 무엇이 증명되었는지가 저장됩니다. 이력이 회귀를 막는 장치로 활용됩니다.

Anthropic의 Dario Amodei는 최신 Claude가 낸 생물학 리드가 75~80% 비율로 검증된다고 밝혔습니다. Claude가 유전자를 스캔해 유전자 없이 조립된 단백질의 예를 찾고 분자생물학의 중심 법칙을 뒤흔들었다고 전했습니다. 원문 설명이 잘려 리드의 정확한 의미와 검증 방식은 확인되지 않았습니다. 비율이라는 단위가 붙었다는 사실에서, 연구 산출물도 맞는지보다 먼저 확인됐는지를 묻게 될 수 있다는 읽기가 나옵니다.

Thinky Machines는 실시간 멀티모달 시스템 Inkling Interaction을 출시했습니다. 환경을 연속적으로 지각하고 실시간으로 액션을 실행하는 구조입니다. 제품 출시 보도라서 성능 지표는 확인되지 않았습니다. 지각에서 액션까지 도는 루프가 빨라지면 한 걸음마다 사람이 승인하기 어렵습니다. 승인 자리에 정책이 서게 됩니다.

세 건을 나란히 놓으면, 에이전트가 만들어내는 산출물의 크기와 속도가 검증 비용을 병목으로 밀어올립니다. 한 달에 1,100만 줄을 증명이라는 형태로 돌려놓은 기록은, 에이전트 코딩이 쓸 만함을 넘어 믿을 만함을 요구하기 시작했다는 뜻입니다. swarm을 돌리는 조직에는 산출물과 함께, 산출물이 나온 경로를 남기는 장치가 필요합니다.

## 기본값이라는 결정

Google은 FTC의 소송을 10억달러에 합의하기로 했습니다. 소송의 쟁점은 약 470만 명의 미국 아동에게 Gemini AI를 기본 설정으로 활성화한 사실입니다. 아동 대상이 아니어도 구조는 같습니다. 기본값은 사용자가 고르지 않은 선택인데, 실제로는 가장 많은 사람에게 적용된 결정이 됩니다. 10억달러는 기본 설정이 내린 결정의 가격표에 가깝습니다.

기본값 문제는 사내에서도 같은 얼굴로 나타납니다. 새 에이전트를 하나 배포할 때 어떤 도구를 기본 허용할지, 어떤 데이터에 기본 접근권을 줄지는 배포 당일에만 정할 일이 아닙니다. 몇 달간 끌어가는 문제가 됩니다. 아동 여부와 상관없이, 기본 설정은 조직이 무엇을 기본으로 두는가로 기억됩니다. 켜 두면 허용되고 꺼 두면 막히는 구조에서는 기본값 자체가 정책이 됩니다.

동의 설계는 제품 화면에서 끝나지 않습니다. 누가 언제 어떤 설정을 켰는지, 변경의 승인자가 누구인지, 근거 문서가 어디에 남았는지를 적어 두지 않으면 사후에 설명할 방법이 없습니다. 합의 금액이 크다는 사실보다도, 합의의 지점이 기본 설정이었다는 사실이 더 크게 읽힙니다. 기업의 에이전트에게도 같은 질문이 적용됩니다. 어떤 도구를 기본 허용했고, 누가 그 허용을 검토했는지가 남아야 합니다.

OpenAI의 GPT-6.3 Astra가 미국 하원의원들의 영상에서 입 모양을 판독하는 데 쓰였다는 보도도 있습니다. Alexandria Ocasio-Cortez를 포함한 의원들의 영상이 대상입니다. 1992년 Trump-Epstein 관련 영상에서 립 리더의 해석을 재구성하는 일에도 사용된 것으로 전해집니다. 사용 배경과 목적에 관한 세부 정보는 원문이 잘려 확인되지 않았습니다. 공개된 영상만으로도 대화가 재구성될 수 있다면, 기록의 단위가 이미 바뀌었다는 뜻입니다.

분쇄된 종이에서도 같은 일이 진행됩니다. Jeffrey Epstein의 개인 섬에서 발견된 분쇄 종이를 AI로 재구성한 결과에, Amazon 영수증과 직원 디렉터리가 포함된 것으로 전해졌습니다. 카펫과 혈액 얼룩 제거제를 산 내역까지 그대로 남아 있습니다. 단일 출처 보도이고 세부 내역은 확인되지 않았습니다. 지운 것으로 여긴 기록이 되살아나는 구조는, 감사 로그를 남기는 일이 선택 사항이 아니라는 점을 말해줍니다.

하드웨어에는 규제가 들어왔습니다. 조직 안에서는 권력이 모였습니다. 모델은 공개되었고 기록은 되살아났습니다. 이 기사들은 서로 무관해 보이지만 같은 자산의 다른 얼굴을 가리킵니다. 컴퓨트와 데이터의 통제권이 값어치 있는 항목으로 다시 계산되기 시작했습니다. 조달 가격표에는 이제 공급 경로와 감사 기록의 비용이 함께 들어갑니다.

## 스위치의 위치를 확인하는 방법

오늘의 열 건을 겹치면 질문이 하나로 모입니다. 스위치는 누구의 손에 있는지가 물어야 할 질문입니다. ThakiCloud는 이 질문을 제품 구조로 받아들이고 있습니다. Paxis는 ThakiCloud의 Agent-Native Cloud이며 v1.1 GA 정식 제품입니다. 소버린 또는 온프렘 Kubernetes(ai-platform) 구성이 여기서 동작합니다. 칩 규제나 벤더의 원격 기능 탑재 여부가 바뀌어도, 내 데이터센터에 떠 있는 클러스터는 내 통제 아래 남습니다. 오픈웨이트 서빙도 같은 축 위에 올라갑니다. 미스트랄 5 플래시 같은 공개 가중치 모델을 자기 장비에 올리면, 모델 교체와 장비 이관을 한 덩어리로 결정할 수 있습니다.

실행 방식의 질문도 남아 있습니다. 에이전트가 코드를 쓰고 영상을 읽고 도구를 조정하는 흐름에서, 기업의 확인 대상은 결과물에서 실행 경로로 넓어집니다. Paxis에서 Policies와 Audit Logs는 일급 리소스로 다뤄집니다. 에이전트 swarm은 격리 샌드박스 안에서 돌립니다. Skills와 Tools는 MCP 커넥터와 스킬 마켓으로 이어집니다. CostRouter는 작업별 모델 선택으로 비용을 나눕니다. 자율도는 L0에서 L3까지 단계가 나뉘어, 누가 어디까지 승인 없이 할 수 있는지가 정책으로 정해집니다.

기본 설정 하나로 10억달러가 나간 사례는, 제품 디테일이 규제 비용이 되는 경로를 보여줍니다. 컴퓨트를 빌리는 일은 끊길 수 있는 일이 되었습니다. 리모컨은 결국 누구의 손에 있는지, 그리고 손의 기록이 남아 있는지가 오늘의 질문입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/compute-with-a-remote-control/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [Dario Amodei Says Latest Claude Biology Leads Hold Up 75% to 80% of the Time](https://huggingnews.com/ai/dario-amodei-says-latest-claude-biology-leads-hold-up-75percent-to-80per-91603d16)
- HuggingNews, [US to Require Software That Bricks AI Chips If They Reach China](https://huggingnews.com/ai/update-us-to-require-software-that-bricks-ai-chips-if-they-reach-china-30f22382)
- HuggingNews, [Google to Pay $1B to Settle FTC Claims Over Default AI for 4.7 Million Children](https://huggingnews.com/ai/google-to-pay-1b-to-settle-ftc-claims-over-default-ai-for-47-million-chi-b5966e4f)
- HuggingNews, [AI-Rebuilt Epstein Files Reveal Blood-Stain Remover Purchases and Staff Directory](https://huggingnews.com/ai/ai-rebuilt-epstein-files-reveal-blood-stain-remover-purchases-and-staff-b11b06cf)
- HuggingNews, [Mercor CEO Denies Selling US AI Data to China, Ends Sales This Month](https://huggingnews.com/ai/mercor-ceo-denies-selling-us-ai-data-to-china-ends-sales-this-month-4c3f1266)
- HuggingNews, [GPT-6.3 Astra Used to Lip-Read Lawmakers and 1992 Trump-Epstein Footage](https://huggingnews.com/ai/update-gpt-63-astra-used-to-lip-read-lawmakers-and-1992-trump-epstein-fo-b13dd16b)
- HuggingNews, [Thinky Machines Debuts Inkling Interaction for Real-Time Multimodal Tool Coordination](https://huggingnews.com/ai/thinky-machines-launches-inkling-interaction-multimodal-ai-c43bc184)
- HuggingNews, [Mistral 5 Flash Tops Non-Chinese Open-Weight AI Models on Intelligence Index](https://huggingnews.com/ai/mistral-5-flash-tops-non-chinese-open-weight-ai-models-on-intelligence-i-a1a91d0c)
- HuggingNews, [Sergey Brin's Control of Google AI Compute Drove Top Executives to Rivals](https://huggingnews.com/ai/sergey-brins-control-of-google-ai-compute-drove-top-executives-to-rivals-bfdff387)
- HuggingNews, [Axiom's AI Agents Formally Verify OpenSSL Client Paths in Under a Month](https://huggingnews.com/ai/axioms-ai-agents-formally-verify-openssl-client-paths-in-under-a-month-41e50c88)