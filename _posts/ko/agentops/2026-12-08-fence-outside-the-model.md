---
title: "펜스는 모델 바깥에 있다"
excerpt: "제일브레이크 138개가 0이 됐다. 변한 가중치는 없다. 감사관은 연구소로 들어오고, 에이전트는 펜스를 시험하고, 표준은 펜스를 회사 사이로 연결한다."
seo_title: "펜스는 모델 바깥에 있다 | 안전이 실행 레이어의 인프라가 된 날"
seo_description: "Goodfire 모니터가 Kimi K3.1 Pro의 유니버셜 제일브레이크를 138에서 0으로 만들었다. ASSURE Act는 주 감사관을 연구소 안에, Nvidia 컨소시엄은 에이전트 표준을 바깥으로 끌어온다. 오늘 아침 Hugging News 분석."
date: 2026-12-08
last_modified_at: 2026-12-08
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
audiobook: "https://drive.google.com/file/d/1FrmduwWVvZHdwdcL8uFTV0W-MEd9Cw8I/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

같은 아침, 138개의 제일브레이크가 0이 됐습니다. 변한 모델 가중치는 없습니다.

모델은 제자리에 두고 안전 레이어를 바깥에 붙인다는 것, 그것이 오늘 아침의 AI 뉴스에서 가장 자주 반복되는 장면입니다. 캘리포니아의 법안은 주 감사관을 OpenAI와 Anthropic 같은 연구소 안에 앉히려 하고, Cognition은 에이전트 스웜으로 라이브 애플리케이션을 공격하게 하고, Nvidia 등 4개사는 에이전트가 회사 사이에서 데이터와 기억을 주고받는 표준을 세우고 있습니다.

가중치는 매일 더 많이 풀리고 그 위에서 무엇이 허용되는지, 무엇을 기록하는지, 무엇을 막는지를 가르는 레이어는 매일 더 두꺼워집니다. 여는 힘과 닫는 힘이 같은 날에 움직입니다. 오늘 아침 다이제스트의 진짜 모양은 바로 이것입니다.

## 138을 0으로 만든 모니터

이날의 주인공은 Goodfire AI입니다. 오픈웨이트 모델 Kimi K3.1 Pro를 위한 무료 안전 모니터 10개를 내놓았습니다. 결과는 즉각적이었습니다. 138개였던 유니버셜 제일브레이크가 0이 됐고 Far AI의 레드티밍에서는 모니터가 성공 사례의 99.9% 넘게를 포착했습니다.

유니버셜 제일브레이크란 하나의 공격이 여러 문을 한꺼번에 열 수 있다는 뜻입니다. 가중치가 같아도 실행 환경이 다르면 열리는 문이 달라집니다. 그래서 답은 모델 안이 아니라 모델 옆에서 찾았습니다. Kimi K3.1 Pro의 가중치는 한 바이트도 달라지지 않았고 모델 자체가 더 안전해지지는 않았습니다. 더 안전해진 것은 모델이 도는 환경입니다.

예전에는 안전이 모델과 함께 팔리는 속성이어서 안전한 모델을 사야 했습니다. 이제 모델 옆에 따로 모니터를 놓고 그 결과를 138에서 0이라는 숫자로 측정할 수 있게 됐습니다. 모니터를 10개나 무료로 풀었다는 점도 놓치면 안 되겠습니다. Kimi 생태계를 넓히는 움직임인 동시에, '안전 레이어'가 독립 상품으로 거래될 수 있다는 시그널이기도 합니다.

또 한 가지 눈여겨볼 것은, 그 모니터를 만든 쪽이 Kimi를 만든 회사가 아니라는 사실입니다. 모델은 열려 있고 그 위에 안전 레이어를 놓고 결과를 숫자로 증명하는 세 번째 주체가 등장했기 때문입니다. 안전이라는 영역이 모델 벤더의 독점이 아니라, 실행 환경에 붙는 분기가 되고 있다는 뜻입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/fence-outside-the-model/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 건물 안으로 들어온 감사관

규제 쪽에서도 같은 방향이 밀고 있는 셈입니다. 캘리포니아의 제안 법안, ASSURE Act는 주(州)가 지정한 안전 감사관을 OpenAI와 Anthropic 같은 AI 개발사 안에 상주시키려는 내용을 담고 있습니다. 감사관에게 모델 출시를 차단하는 권한까지 주려 한다는 뜻입니다. 제안 단계라서 최종 문구는 달라질 수 있지만 방향은 명확하게 읽힙니다. 감사관을 건물 밖에서 서류를 받는 사람에서, 건물 안에 들어가서 일을 하는 사람으로 바꾸겠다는 것입니다.

감사관이라는 자리가 연구소 안에 고정되면, 모델 출시 일정은 기술적 준비가 아니라 감사를 받는 일정으로 바뀌어 버립니다. 그렇다면 기업 안에서는 누가 감사관입니까. 자기 에이전트가 무엇을 했는지를, 자기가 보여줄 의무가 있기 때문입니다. 주 정부가 감사관을 보내는 법안, 벤더가 모니터를 무료로 주는 뉴스, 공격을 제품화한 보안 도구까지, 오늘의 뉴스는 다 같은 질문을 다른 말로 던지고 있는 셈입니다.

법안이 통과된다는 상정을 잠시 받아 들여 볼 가치가 있습니다. OpenAI든 Anthropic이든, 출시 일정이 기술 준비를 통과하는 일정이라면, 그 다음 문은 감사를 통과하는 일정이 됩니다. 안전 감사관이 상주하는 연구소에서 모델은 연구의 산물이 아니라, 감사를 받는 행위자가 됩니다. 그 관점은 기업 안으로 들어오면 더 무겁습니다. 규제 당국이 연구소를 감시하는 동안, 기업의 에이전트를 감시하는 자리는 아직 비어 있습니다.

## 이제 펜스 자체가 시험 대상

Cognition이 Devin Red Teaming을 출시했습니다. Devin Security 안의 도구로, AI 에이전트 스웜이 라이브 애플리케이션에 대한 공격을 시뮬레이션하고 취약점을 찾아냅니다. 함께 1억 달러가 넘는 무료 크레딧을 풀었습니다.

이 뉴스는 두 번 읽을 가치가 있습니다. 첫째, 에이전트가 보안 영역으로 들어왔습니다. 과거에는 에이전트의 대상이 비즈니스 워크플로였다면, 이제는 공격받기도 하는 라이브 애플리케이션이 대상입니다. 둘째, 공격 대상이 라이브 애플리케이션입니다. 에이전트가 프로덕션 시스템에 붙는 순간, 실행 환경인 펜스는 24시간 내내 시험대에 오릅니다. 에이전트가 붙는 시스템이 곧 공격 표면이 되는 시대에, 펜스의 두께를 미리 알려 주는 서비스이기 때문입니다.

크레딧 규모가 1억 달러를 넘으면, 그 의미는 조금 달라집니다. 공격 시뮬레이션을 크레딧과 함께 뿌리면, 기업은 '우리도 한 번 당해 보자'는 검증을 실험이 아니라 예산 항목으로 받아들이게 됩니다. 공격이 상시화되면 방어는 이벤트가 아니라 실행 환경의 상수가 됩니다. 138개의 제일브레이크를 0으로 잡아내는 모니터는 추가물이고 격리는 전제 조건입니다. 공격수가 에이전트 스웜이라면, 에이전트가 일하는 환경은 호스트 시스템과 분리돼 있어야 합니다.

아울러 에이전트 자동화의 영역이 비즈니스 워크플로에서 보안 운영까지 넓어졌다는 점도 짚어야 합니다. 공격을 시뮬레이션하는 것도 에이전트이고 업무를 처리하는 것도 에이전트인 순간, '에이전트가 일하는 자리'라는 개념은 하나로 수렴합니다. 어디서든 같은 질문이 적용됩니다. 이 에이전트에게 무엇을 맡길 수 있고 어떤 흔적을 남겨야 하는지가 그 답입니다.

## 펜스가 회사 사이에서 연결될 때의 규칙

Nvidia, Microsoft, OpenAI, Notion이 AI 에이전트용 오픈 표준을 만들 컨소시엄을 꾸리고 있습니다. 목표는 서로 다른 회사의 에이전트가 데이터와 기억을 주고받는 것입니다. 표준은 펜스를 연결합니다.

한 회사 안에서는 자기 에이전트에 대한 신뢰가 자기 담 안의 이야기입니다. 다른 회사의 에이전트와 대화를 나누게 되는 순간, 펜스는 공유 경계가 되고 내부에서 답할 수 없던 질문이 올라옵니다. 누구의 에이전트가 어떤 데이터에 닿았는지, 어떤 기억이 넘어갔는지가 그것입니다.

컨소시엄 멤버의 구도도 짚어 볼 만합니다. 멤버를 나열하면 반도체, 클라우드, 모델, 그리고 애플리케이션입니다. Notion 같은 업무 도구 회사가 이름을 올렸다는 것은, 표준을 만드는 자리가 인프라 회사들의 회의실이 아니라 에이전트가 실제로 일하는 자리라는 뜻입니다. 데이터와 기억이 넘나드는 경계에서 '누가 무엇을 했는지'를 쓰는 형식이 정해지지 않으면, 연결은 연결대로 되고 기록은 기록대로 안 되는 틈이 생깁니다. 표준이 넓어질수록, 그 형식은 기록될 수 있는 공통 언어가 돼야 합니다.

왜 지금인가를 물으면, 답은 이 컨소시엄의 멤버 목록 안에 숨어 있습니다. 에이전트가 회사 안을 넘어 회사 사이로 움직이기 시작한 시점이기 때문입니다. 연결이 빨라질수록, 연결의 규칙을 정하려는 손도 빨라집니다.

## 같은 다이제스트, 반대 방향으로 흐른 가중치

같은 아침의 여는 쪽도 움직였습니다. Vidu가 S3 실시간 영상 모델의 코드와 가중치를 오픈소스로 내놓으면서 개발자가 오프라인에서 말하는 아바타 생성과 영상 편집을 하도록 열어 놨습니다. Cohere의 오픈웨이트 음성인식 모델 Transcribe 2.0은 FLEURS 벤치마크에서 가장 낮은 단어 오류율을 기록해, Hugging Face 오픈 ASR 리더보드 1위에 올랐습니다. Alibaba도 자체 브랜드 HappyWan으로 Wan 4.0 영상 모델을 fal, Venice 같은 서드파티 플랫폼을 통해 출시했습니다.

자본은 같은 방향으로 흐릅니다. Jane Street가 CoreWeave에 30억 달러를 추가로 넣었습니다. 예상되는 고객 선지급금 15억 달러와 앳더마켓 방식의 6억 5천만 달러를 더하면, CoreWeave는 2027년까지 AI 실행 바클로그를 안고 갈 자금 그림을 확보했습니다.

바클로그라는 단어의 무게를 느껴 보면 좋습니다. 2027년까지 실행해야 할 작업이 쌓여 있다는 뜻이니까, 에이전트가 '돌고 있다'가 아니라 '계속 돌아야 한다'는 뜻입니다. 계속 돌아야 할 에이전트 앞에 자본이 30억 달러를 더 얹는 것은, 실행 환경이 단기 비용이 아니라 자산이라는 계산에서 나온 것입니다.

속도 논쟁도 같은 자리에 있습니다. Anthropic CEO Dario Amodei는 미국 AI 개발의 단독 휴전은 없어야 하고, 의도적으로 속도를 늦추면 1년, 2년의 여유를 살 수 있다는 말을 했습니다. Meta의 Muse 에이전트가 EU 27개 회원국 전체로 확대된 날, Shopify 주가는 월요일에 9% 올랐습니다. 여는 쪽과 닫는 쪽이 순서가 아니라 같은 타임라인에서 동시에 일어난다는 것이, 오늘 아침의 포인트입니다.

Amodei의 말은 겉으로는 속도에 대한 이야기처럼 들립니다. 그러나 '단독 휴전은 없다'고 선을 긋고 '느려지면 1년, 2년을 산다'는 셈을 함께 꺼내는 것은, 속도가 지금 업계에서 가격과 같은 자산이 됐다는 증거이기도 합니다. Muse의 EU 전면 확대가 Shopify 주가를 움직이는 아침의 뉴스에서, 느려질 여유를 논의한다는 것 자체가 신호입니다.

## 그렇다면 펜스는 어디에서 세워지는가

오늘 아침의 뉴스는 뼈를 빼면 한 문장으로 모입니다. 오픈웨이트 모델이 기본이 됐고 안전과 감사, 연동은 모델 바깥의 독립된 인프라로 지어지고 있다는 것입니다. 기업은 네 가지를 한꺼번에 답해야 합니다. 데이터가 안 나가는 모델이 도는지, 에이전트 스웜이 라이브 애플리케이션을 때리는 순간 실행 환경이 분리되는지, 누가 무엇을 했는지 보여줄 수 있는지, 표준이 왔을 때 다른 회사의 에이전트와 손잡을 수 있는지가 그것입니다.

ThakiCloud의 에이전트 네이티브 클라우드 Paxis는 정식으로 출시된 제품, v1.1 GA입니다. 그리고 이 네 질문에 대해 이미 답을 내놓은 형국이기도 합니다. Paxis에서 스킬, 도구, 정책, 감사 로그는 사후 처리가 아니라 플랫폼의 일급 리소스로 관리됩니다. 자율도는 L0에서 L3로 나누어, 에이전트에게 얼마나 많은 판단을 맡길지를 정책으로 정하는 거버넌스가 되고 정책 게이트가 에이전트가 해서는 안 되는 것을 실시간으로 막으며, 모든 행동은 감사 로그에 쌓입니다.

Goodfire의 모니터가 포착하고 ASSURE의 감사관이 차단 권한을 갖고 Devin의 스웜이 두드리는 세 장면을 Paxis의 언어로 번역하면, 감지, 정책 게이트, 격리 실행이라는 일급 리소스가 그 자리에 이미 놓여 있다는 뜻입니다.

에이전트는 격리 샌드박스 안에서 일합니다. Devin Red Teaming이 라이브 애플리케이션을 두드리는 시대에, 이것이 전제 조건이라는 것은 오늘 아침의 뉴스가 그대로 보여 준 것입니다. 오픈웨이트 모델은 소버린, 온프레미스 K8s, 즉 ai-platform 위에서 서빙되도록 만들어져서, Vidu의 오프라인 영상 모델이나 Cohere의 음성인식이 그대로 들어옵니다. 표준이 정리되면 MCP 커넥터와 스킬 마켓을 통해 바깥의 에이전트와 연결됩니다. CostRouter가 작업별로 모델까지 골라 주어서 오픈 모델 풀이 커져도 한 모델에 묶일 필요가 없습니다.

오늘 아침의 다이제스트가 보여준 방향은 이것입니다. 펜스는 모델 바깥에서 지어지고 모델은 오픈으로 남겨지는 것입니다. 기업이 결정해야 할 것은, 그 펜스를 프로젝트로 둘지, 인프라로 둘지입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/fence-outside-the-model/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [Anthropic CEO Rules Out Unilateral US AI Pause, Says Slowdown Could Buy a Year or Two](https://huggingnews.com/ai/anthropic-ceo-rules-out-unilateral-us-ai-pause-says-slowdown-could-buy-a-c42157ff)
- HuggingNews, [Jane Street Invests Additional $3B in CoreWeave to Fund AI Backlog Through 2027](https://huggingnews.com/ai/jane-street-invests-additional-3b-in-coreweave-to-fund-ai-backlog-throug-760de04d)
- HuggingNews, [California Bill Would Embed State Auditors in AI Labs and Grant Power to Block Model Launches](https://huggingnews.com/ai/california-bill-would-embed-state-auditors-in-ai-labs-and-grant-power-to-f9dcbbd7)
- HuggingNews, [Nvidia, Microsoft, OpenAI and Notion Form Consortium for AI Agent Standards](https://huggingnews.com/ai/nvidia-microsoft-openai-and-notion-form-consortium-for-ai-agent-standard-ce1605ac)
- HuggingNews, [Cohere's Transcribe 2.0 Tops Hugging Face Open ASR Leaderboard as Most Accurate Open Model](https://huggingnews.com/ai/coheres-transcribe-20-tops-hugging-face-open-asr-leaderboard-as-most-acc-0ba9e7f9)
- HuggingNews, [Shopify Stock Jumps 9% as Meta Expands Muse AI Agent to 27 EU States](https://huggingnews.com/ai/shopify-stock-jumps-9percent-as-meta-expands-muse-ai-agent-to-27-eu-stat-ce4e34d2)
- HuggingNews, [Alibaba Launches HappyWan Video Model After Stealth Version Tops Higgsfield Arena](https://huggingnews.com/ai/alibaba-launches-happywan-video-model-after-stealth-version-tops-higgsfi-0d963d00)
- HuggingNews, [Goodfire Safety Monitors Cut Kimi K3.1 Pro Universal Jailbreaks From 138 to 0](https://huggingnews.com/ai/goodfire-safety-monitors-cut-kimi-k31-pro-universal-jailbreaks-from-138-243a4857)
- HuggingNews, [Vidu Open-Sources S3 Video AI Models for Real-Time Avatars and Editing](https://huggingnews.com/ai/vidu-open-sources-s3-video-ai-models-for-real-time-avatars-and-editing-e9fa4cfa)
- HuggingNews, [Cognition Launches Devin Red Teaming Agent Swarm With $100M+ in Free Credits](https://huggingnews.com/ai/cognition-launches-devin-red-teaming-agent-swarm-with-100m-in-free-credi-25664030)

