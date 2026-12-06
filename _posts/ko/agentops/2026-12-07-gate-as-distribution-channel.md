---
title: "게이트는 유통채널"
excerpt: "오늘 아침, 8GB 폰에서 2비트 모델이 돌았고, 다른 편에서는 네 개의 기관이 게이트를 만들고 있었습니다. 에이전트에 유통 통로가 생기면 게이트는 제동이 아니라 운영체제입니다."
seo_title: "게이트는 유통채널 | ThakiCloud 기술 블로그"
seo_description: "오늘 AI 뉴스에는 두 가지가 동시에 일어났습니다. 능력은 가장 싼 하드웨어로 가고, 허용의 게이트는 높아졌습니다. 에이전트를 운영하는 기업에 이 두 줄이 무엇을 의미하는지 분석합니다."
date: 2026-12-07
last_modified_at: 2026-12-07
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - ai-frontier
  - llmops
  - paxis
  - thakicloud
categories:
  - agentops
audiobook: "https://drive.google.com/file/d/1ZGFUATGTYk891S54-SxRvzG3-uDh3Aqd/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

오늘 AI 뉴스는 두 줄로 읽어야 합니다. 한 줄은 능력으로, 가장 싼 하드웨어 쪽으로 향합니다. 다른 한 줄은 게이트로, 허용의 기준이 높아지고 있습니다. 둘 다 같은 에이전트를 다루기 때문에, 두 줄은 같은 아침에 함께 나왔습니다. 에이전트에 유통 통로가 생기면, 게이트는 제동이 아니라 운영체제입니다. 오늘 뉴스 속의 숫자와 기관명 하나하나가 바로 그 증거입니다.

## 엣지와 센터의 능력 기록

첫 번째 증거는 폰에서 시작합니다. Atomic Chat이 알리바바의 오픈 웨이트 모델 Qwen4-35B-A3B를 RAM 8GB의 iPhone 16 Pro에서 로컬로 구동했습니다. 2비트 GGUF, 24GB 빌드라는 압축 덕분이었습니다. 또 다른 양자화 방식은 RTX 3090에서 초당 1,004토큰을 기록했습니다. 이제 35B급 모델이 폰에 들어갑니다. 데이터가 기기를 떠나지 않는 로컬 추론의 전제 조건은 소형 모델에만 머물지 않게 됐습니다.

소비자용 GPU에서도 별도 엔진이 기록을 세웠습니다. Neon 순수 어셈블리 추론 엔진이 RTX 5090에서 35B급 Qwen4 모델을 초당 392토큰 처리했습니다. CUDA 플랫폼을 우회해야만 이 속도가 나온다는 사실 자체가, 추론의 병목이 플랫폼 소프트웨어에도 있음을 뜻합니다. 하드웨어 위에서 어떤 엔진을 돌리느냐가, 다시 속도와 비용의 변수로 올라옵니다.

능력은 엣지 쪽으로만 흐르지 않습니다. 센터는 더 커지고 있습니다. Eh AI 집계 기준, Colossus 2는 IT 전력 1,246MW로 세계 최대 AI 데이터센터가 됐습니다. 30일 안에 용량이 2배로 늘어날 예정이라고 합니다. 이미 아마존의 최신 데이터센터를 상회하는 규모입니다. 데이터센터의 크기가 이렇게 커지면, 성능과 비용을 좌우하는 변수는 배치로 이동합니다. 어떤 워크로에 어느 클러스터를, 언제, 얼마나 배정하느냐가 답이 됩니다.

이번에는 능력이 생산 단계로 이동했습니다. PreTrainBench는 AI 에이전트가 베이스 모델의 학습을 자동화할 수 있는지를 측정하는 신규 벤치마크입니다. 여기서 학습 자동화란, 에이전트가 모델을 직접 만든다는 뜻입니다. 첫 테스트에서 Gemini 4 Neon이 35.6%로 1위를 차지했습니다. 1위 점수가 35.6%인 것은, 아직 에이전트가 학습 파이프라인을 끝에서 끝까지 몰아가지 못한다는 뜻이기도 합니다. 다만 방향은 정해졌고 남은 것은 속도와 안정성입니다.

이 능력의 측정마저 불확실해지고 있습니다. '루프드' Qwen4-35B-A3B의 재실행은 475개 테스트 문제 중 368개를 풀어 표준 모델과 동점을 기록했습니다. 이전 평가는 재검토를 필요로 합니다. 모델 성능이 빨리 올라갈수록, 누가 어떻게 측정했는지에 대한 기록이 더 필요해집니다.

이 기록들 사이에서 능력의 단가는 모든 방향에서 내려갑니다. 폰에서도, 소비자용 GPU에서도, 학습 단계에서도, 거대한 데이터센터에서도. 그리고 단가가 내려가는 속도가, 게이트를 올리는 속도입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/gate-as-distribution-channel/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 국가, 산업, 유통업자, 플랫폼의 네 게이트

첫째는 국가입니다. 미국 NSA가 AI 암호학 연구에 대한 광범위한 규제를 검토 중이라는 보도가 나왔습니다. 연구자에게 연방 보안 허가를 요구하는 방안이, 그리고 연구에 대한 사전 검토 절차가 함께 검토 대상입니다. 연구를 하는 사람에게 허가를 먼저 묻겠다는 방향입니다. 암호를 풀 수 있는 방법을 연구하는 데 허가가 필요해지면, AI 연구는 허가제 영역으로 들어갑니다. 이 논의는 연구 단계에서 시작됩니다. 최종적으로는 모델을 어디에서, 데이터는 어디에서 만드느냐라는 질문으로 이어집니다.

둘째는 산업 자체입니다. OpenAI가 다른 AI 연구소들과 함께 인간 대비 AI 모델 지능 상한을 논의하고 있습니다. CEO 샘 올트만이 이 같은 사실을 밝혔고 거론된 안은 'perplexity cap'입니다. 상한을 정할 주체도 아직 정해지지 않았습니다. 회사들끼리 협의해서 정하는 쪽으로 움직입니다.

셋째는 유통업자입니다. eBay가 어린이용 AI 챗봇 완구의 판매를 금지했습니다. 안전 테스트에서 일부 제품이 폭력적이거나 불쾌감을 주는 콘텐츠, 또는 연령에 부적합한 콘텐츠를 생성할 수 있다는 것이 확인됐기 때문입니다. 유통업자가 먼저 자체 안전 테스트를 했고 그 결과 금지가 내려왔습니다. 규제보다 금지가 먼저 온 셈입니다. 문제는 완구에 있지 않습니다. 정책 없이 출력을 내는, 완구 안에 있는 모델에 있습니다.

넷째는 플랫폼입니다. 애플이 AI 에이전트 전용 App Store 구축을 검토 중이라는 보도가 나왔습니다. 보도에 따르면 iPhone 앱과 에이전트를 번들링하고 에이전트의 자동 설치 과정까지 지원하는 모델입니다. 이 스토리가 오늘의 주제를 가장 잘 압축합니다. 앱이 설치되면 에이전트가 자동으로 함께 설치되는 구조라면, 설치 버튼을 누르는 순간이 곧 에이전트를 실행에 놓는 순간이 됩니다. 에이전트는 더 이상 앱 안의 기능이 아닙니다. 유통의 대상이 됐습니다. App Store 리뷰가 앱이 내 스마트폰에서 무엇을 하는지 검사하듯, 에이전트 리뷰는 그 에이전트가 기업의 어디까지를 건드리는지를 검사하게 됩니다.

## 게이트는 유통의 운영체제

왜 능력의 기록과 게이트의 건설이 같은 날 일어났을까요. 두 줄이 같은 대상을 다루기 때문.

앱 스토어가 생긴 뒤, 리뷰 절차는 앱 경제를 죽이지 않았습니다. 대신 유통의 전제 조건이 됐습니다. 유통에는 세 가지 질문에 답해야 합니다. 이걸 설치할 수 있는가, 무엇을 할 수 있는가, 그리고 잘못되면 누가 책임지는가.

앱과 에이전트는 여기서 갈라지는 셈. 앱은 배포 전에 바이너리를 점검하면 됩니다. 에이전트는 배포 이후에도, 환경과 대화하며 계속 행동합니다. 미리 점검해 놓을 수 있는 것이 제한적인 이유. 그래서 에이전트 유통의 리뷰는, 배포 전 검사에서 실행 중 정책과 실행 후 감사로 이동합니다. 분배되는 단위 자체가 추론을 실행하는 단위인 이상, 공급망도 세 층으로 늘어납니다. 모델을 만드는 쪽, 에이전트를 만드는 쪽, 그리고 그 에이전트를 유통하는 쪽. 층이 늘면 각 층에 걸어야 할 게이트도 늘고 플랫폼의 상점 심사 하나로는 커버하지 못하는 틈이 생깁니다.

오늘의 뉴스 속 네 개 게이트는, 바로 이 세 질문이 다른 높이에서 다시 쓰인 것입니다. 국가는 누가 연구하는지를, 회사는 어느 정도 지능까지 허용할지를, 유통업자는 출력이 안전한지를, 플랫폼은 어떻게 유통될지를, 각각 묻습니다.

에이전트가 유통되는 상품이 되려면, 자기만의 권한 체계가 있어야 합니다. 앱 생태계에는 샌드박싱과 권한 다이얼로그, 업데이트 리뷰가 이미 있습니다. 에이전트는 자율도 등급, 정책 게이트, 그리고 나중에 보여줄 수 있는 감사 로그를 갖추어야 합니다. 게이트는 유통을 가능하게 만드는 장치입니다. 게이트가 높을수록, 그 안의 유통은 넓어집니다.

## 기업을 운영하는 질문은 다릅니다

에이전트를 운영 중인 기업은 플랫폼의 게이트, 국가의 게이트를 기다릴 수 없습니다. 해야 할 일이 그 틈에서 일어나기 때문입니다. 내부 게이트가 없으면, 플랫폼의 게이트와 정부의 게이트가 대신 답합니다. 그때 답은 대개, 안 됩니다 쪽으로 나옵니다.

내부의 질문은 구체적입니다. 이 에이전트는 무엇을 할 수 있고 어느 정도까지 알아서 갈 수 있으며 무엇을 했고 어떤 작업에 어떤 모델을 썼으며 어디서 실행됐는가. 이 다섯 질문은 한 번 답하고 끝나는 것이 아닙니다. 매일, 매 작업마다 다시 답을 내야 합니다.

고객 문의를 다루는 에이전트를 예로 들어 보면, 답의 자리가 보입니다. 무엇을 할 수 있는가는 정책을 정하기 때문. 환불과 상담 기록 수정까지만인가, 고객 정보 조회까지만인가. 어디까지 알아서 갈 수 있는가는 자율도 등급이 정합니다. 등급이 오를수록 사람의 개입은 줄고 정책의 범위는 넓어집니다. 무엇을 했는가는 감사 로그가 남깁니다. 어떤 작업에 어떤 모델을 썼는가는 작업별 모델 선택이 기록합니다. 어디서 실행됐는가는 실행 환경이 보여 줍니다. 이 다섯 답이 전부 있을 때, 그 에이전트는 운영 대상으로서의 자격이 생깁니다.

측정의 불확실성도 결국 거버넌스 문제입니다. 벤치마크 결과 자체가 재검토를 필요로 하는 세상이면, 기업은 단일 숫자를 받아들이기 어렵습니다. 에이전트를 도입하기 전에 검증 단계와 재측정 기준을 설계해야 합니다. 도입 이후에는, 시점별로 무엇이 바뀌었는지 증명할 기록이 필요합니다. 그것은 감사 트레일을 만드는 일과 같은 작업입니다.

오늘의 뉴스는 마지막 질문에 대한 답을 바꿉니다. 2비트 모델이 폰에서 돌고 35B급 추론이 소비자용 GPU에서 실행되면, 에이전트를 자기 환경에서 돌리는 것은 이제 예산이 정하는 문제입니다. 실행 레이어의 비용은 내려갔습니다. 주권과 감사에 대한 요구는 오름만 올랐습니다. 미국의 허가제 논의가 현실이 될 경우, 암호에 가까운 데이터를 다루는 조직은 연구실조차 허가 영역 안에 들어가야 합니다. 그런 조직에는 클라우드에서 돌려보라는 답이 더 이상 통하지 않습니다. 그 조직들은 국방, 공공, 금융 업종입니다. 자기 데이터센터 안에서 돌아가는 게이트가 필요합니다.

## Paxis 렌즈

Paxis는 처음부터 바로 이 지점에 집중해 왔습니다. Paxis는 ThakiCloud의 Agent-Native Cloud이며 현재 정식 제품인 v1.1 GA를 제공하고 있습니다.

설계 선택은 단순합니다. Skills, Tools, Policies, Audit Logs가 일급 리소스로 다루어집니다. 에이전트의 자율도는 L0에서 L3까지 등급화되고 각 행위마다 정책 게이트를 통과한 뒤 감사 로그에 기록됩니다. 실행은 격리 샌드박스에서 일어납니다. 외부 시스템은 MCP 커넥터로 연결되고 스킬은 스킬 마켓에서 조달됩니다. 실행 환경은 소버린이나 온프렘 K8s(ai-platform)으로 선택할 수 있습니다. 작업마다 적절한 모델을 고르는 것은 CostRouter의 역할입니다.

오늘의 네 개 게이트를 Paxis에 대응시키는 것은 어렵지 않습니다. 자율도 등급은 어디까지 갈 수 있는가라는 질문에 대응합니다. 정책 게이트는 각 행위마다 무엇을 할 수 있는지를 묻고 감사 로그는 무엇을 했는지를 기록으로 남깁니다. 격리 샌드박스는 안전 테스트의 역할을 실행 단계에서 대신합니다. 온프렘 K8s는 허가제 논의의 요구를 수용합니다. CostRouter는 작업마다 모델을 골라, 실행 단가의 하락을 비용 절감으로 바꿉니다. perplexity cap 논의가 모델 지능 상한이라는 산업 규범이 된다면, 작업별 모델 선택은 기업이 그 규범에 응답하는 단위 역할을 합니다. 그리고 스킬 마켓과 MCP 커넥터는, 외부 상점을 기다리지 않고 기업이 먼저 자기 유통을 만들 수 있게 하는 부품 역할을 합니다.

능력 쪽은 계속 더 싼 하드웨어로, 게이트 쪽은 계속 더 높은 쪽으로 갈 겁니다. 게이트가 사라질 일은 없습니다. 플랫폼이 짓고 정부가 짓고 아니면 자기가 짓는 것. 남은 질문은, 그 답이 누구의 손에서 나오느냐입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/gate-as-distribution-channel/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [NSA Seeks Security Clearances and Early Review for AI Cryptography Research](https://huggingnews.com/ai/nsa-seeks-security-clearances-and-early-review-for-ai-cryptography-resea-00c62d1c)
- HuggingNews, [Alibaba's Qwen4-35B Runs on iPhone 16 Pro as New Quantizations Hit 1,004 Tokens a Second on RTX 3090](https://huggingnews.com/ai/alibabas-qwen4-35b-runs-on-iphone-16-pro-as-new-quantizations-hit-1004-t-61c73bac)
- HuggingNews, [Sam Altman Says OpenAI Is Discussing Cap on AI Intelligence Relative to Humans](https://huggingnews.com/ai/sam-altman-says-openai-is-discussing-cap-on-ai-intelligence-relative-to-e4d1e794)
- HuggingNews, [Colossus 2 Becomes World's Largest AI Data Center at 1,246 MW, Will Double in 30 Days](https://huggingnews.com/ai/colossus-2-becomes-worlds-largest-ai-data-center-at-1246-mw-will-double-cf1f7e31)
- HuggingNews, [Apple Discusses AI Agent App Store to Bundle Agents With iPhone Apps](https://huggingnews.com/ai/apple-discusses-ai-agent-app-store-to-bundle-agents-with-iphone-apps-2d862694)
- HuggingNews, [Looped Qwen4-35B-A3B Ties Standard Model in Expanded Benchmark Rerun](https://huggingnews.com/ai/looped-qwen4-35b-a3b-ties-standard-model-in-expanded-benchmark-rerun-f189cd13)
- HuggingNews, [Gemini 4 Neon Tops PreTrainBench in First Test of AI-Automated Model Training](https://huggingnews.com/ai/gemini-4-neon-tops-pretrainbench-in-first-test-of-ai-automated-model-tra-147b1e77)
- HuggingNews, [eBay Bans AI Chatbot Toys for Children After Safety Tests](https://huggingnews.com/ai/update-ebay-bans-ai-chatbot-toys-for-children-after-safety-tests-68604c93)
- HuggingNews, [Pure-Assembly Neon Engine Hits 392 Tok/s on RTX 5090 for Qwen4-35B](https://huggingnews.com/ai/update-pure-assembly-neon-engine-hits-392-toks-on-rtx-5090-for-qwen4-35b-316e5241)