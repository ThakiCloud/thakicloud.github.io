---
title: "컴퓨터의 열쇠를 건네준 아침, 자물쇠는 아직 없다"
excerpt: "OpenAI의 Skydive, Google의 무료 Gemini 에이전트, DeepSeek의 OSWorld 정상까지. 세 회사가 같은 아침, 컴퓨터를 대신 조종하는 손을 내밀었습니다. 그런데 이 손에 매는 자물쇠는 아직 빈칸으로 남아 있습니다."
seo_title: "무료 에이전트 세 회사가 나타난 아침 | 컴퓨터 열쇠와 자물쇠"
seo_description: "OpenAI Skydive, Google Gemini 에이전트, DeepSeek V4.1-Flash를 묶어 본 오늘의 AI 뉴스 분석. 에이전트의 전쟁터가 내 컴퓨터로 이동하며, 기업의 리스크는 모델 성능에서 거버넌스로 넘어갔습니다."
date: 2026-12-15
last_modified_at: 2026-12-15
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
audiobook: "https://drive.google.com/file/d/18teQ58e3mZN9xx4FUgEeZkfhQwgvXFrF/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/computer-agent-keys-without-locks/"
---

이번 아침, 세 회사가 같은 날 '컴퓨터를 대신 조종하는 손'을 내밀었습니다. 에이전트의 전쟁터가 채팅창에서 내 컴퓨터로 이동했기 때문. OpenAI는 목소리만으로 맥을 조종하는 Skydive를 내놓았고, Google은 Gmail과 캘린더, Docs와 Sheets 뒤에서 다단계 작업을 처리하는 무료 Gemini 에이전트를 배포하기 시작했으며, DeepSeek는 활성 파라미터 16B급 모델로 컴퓨터 사용 벤치마크 정상에 올랐습니다.

세 건을 나란히 놓으면 공통점이 하나 있습니다. 세 회사 다, 에이전트를 '내 컴퓨터 위에서 일하게' 만들었습니다. 채팅으로 답을 주는 시절을 지나, 파일을 열고 창을 옮겨 버튼까지 누르는 시대로 바뀌었습니다. 문제는 여기서 시작됩니다. 손이 많아진 만큼, 그 손을 묶는 자물쇠는 누가 만들까 하는 질문이 남습니다.

오늘 아침은 또 다른 점에서 특별합니다. 목소리, 무료, 작은 모델이라는 세 손이 한꺼번에 도착했기 때문입니다. 따로따로 왔다면 기존 서사에 조용히 흡수될 수 있었습니다. 다만 셋이 함께 온 것은, 에이전트의 경쟁 단위가 '얼마나 잘 대답하느냐'에서 '얼마나 컴퓨터를 맡겨도 되느냐'로 넘어가고 있다는 신호로 읽힙니다.

![컴퓨터의 열쇠를 건네준 아침, 자물쇠는 아직 없다 개념을 형상화한 이미지](/assets/images/computer-agent-keys-without-locks-hero.webp)
*글의 핵심 개념을 형상화했습니다.*

## 세 회사가 건넨 건, 다 같은 손입니다

Skydive의 포인트는 '손'이라기보다 '목소리'입니다. GPT-6.1로 구동되며 회사 쪽은 최대 26배까지 빠르다고 소개합니다. 마우스를 움직이지 않고 말을 하는 순간 커서와 창이 움직입니다. "열어 봐, 찾아 봐, 옮겨 봐" 같은 구두 명령이 곧바로 커서 이동과 창 조작으로 바뀝니다. 화면을 대신 보는 것도, 클릭하는 것도 목소리의 속도로 빨라진다는 뜻입니다.

Google의 Gemini 에이전트는 또 다른 얼굴을 씁니다. 이용료는 내지 않고 Gmail, 캘린더, Docs, Sheets를 오가는 다단계 백그라운드 작업을 도맡습니다. 이메일을 찾아서 답장을 넣고 일정을 보고 표를 정리하는 수준의 일거리가 채팅창 밖에서 처리되기 시작합니다. 무료라는 점에서 더 예민해집니다. 열쇠를 무료로 주는 것이지, 열쇠로 여는 문 안의 메일과 일정은 그대로 내 것이기 때문입니다.

DeepSeek는 이 목록에서 가장 조용하지만 가장 날카로운 행입니다. V4.1-Flash-1214는 활성 파라미터 16B급으로 OSWorld 컴퓨터 사용 벤치마크에서 83.3%를 기록했습니다. 같은 벤치마크에서 OpenAI의 GPT-6.2 Sol은 75.5%였습니다. Anthropic의 모델에는 아직 미치지 못합니다. 다만, '컴퓨터를 쓰는 일'에서 작은 모델이 큰 모델의 점수를 앞지른 아침이라는 점은 분명합니다. OSWorld는 에이전트가 화면을 직접 조작해 실제 과업을 완수하는지를 점수화하는 벤치마크입니다. 답을 쓰는 시험이 아니라, 일을 끝낸 결과물이 점수가 되기 때문에 읽는 방식이 다릅니다. 벤치마크 점수가 아니라, 점수를 내는 데 드는 무게가 바뀌었습니다. 16B 활성이면 서버를 적게 달고 토큰을 적게 태우는 만큼 같은 과업을 더 자주 돌릴 수 있습니다. 컴퓨터 사용은 더 이상 플래그십 모델의 전유물이 아닙니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/computer-agent-keys-without-locks/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## "위험해서 못 냈다"는 문장이 사라진 자리

그 사이, Anthropic의 CEO Dario Amodei는 CBS '60 Minutes' 인터뷰에서 한 문장을 남겼습니다. 공개를 보류할 만큼 위험하거나 예측 불가능한 모델은 자신들이 가진 적이 없다는 것이었습니다. 장소가 중요합니다. 60 Minutes는 CBS의 시사 인터뷰 프로그램으로, CEO가 대중 앞에서 발언하는 자리입니다. 거기에 '위험한 모델은 없다'고 말하는 것은 조용한 기술적 판단이 아니라, 공개 선언에 가깝습니다.

frontier 모델 기사를 읽다가 "위험해서 안 된다"는 문장을 찾기가 어려워진 지는 꽤 됐습니다. 그런데 오늘처럼, 에이전트가 내 키보드를 직접 두드리기 시작한 아침에 이 말이 나오면 무게가 다릅니다. 여기서 위험은 모델이 아는 것이 아니라, 모델이 할 수 있는 것의 문제가 됩니다.

모델을 내놓는 것까진 괜찮다는 신호일 수 있습니다. 내놓은 모델이 내 컴퓨터 위에서 일을 시작하면, 그 일은 더 이상 모델 회사의 문제가 아니라 내 문제로 넘어온다는 신호이기도 합니다. 두 문장은 같은 아침, 같은 방향을 가리키고 있습니다. 위험의 중심이 '모델이 얼마나 위험한지'에서 '모델을 누가, 어느 범위에서 쓰게 하는지'로 이동하고 있습니다.

![computer-agent-keys-without-locks 슬라이드 1](/assets/images/computer-agent-keys-without-locks-slide-01.webp)

## 열쇠는 왔는데, 자물쇠는 아직입니다

여기서 짚을 신호는 하나, '무료'입니다. Google은 Gemini 에이전트를 무료로 풀었고 OpenAI는 소비자용 Mac 에이전트를 내놨습니다. 소비자 입장에서 열쇠를 받을 비용은 0원입니다. 문제는 자물쇠입니다.

에이전트가 내 Gmail에서 답장을 보낸 순간, 누가 승인했는지, 무엇을 읽었는지, 왜 그 버튼을 눌렀는지는 내 기억에 맡겨집니다. 개인은 "그냥 믿고 쓴다"로 버틸 수 있습니다. 기업이 다를 수 있습니다. 같은 다단계 백그라운드 작업이 회사 메일과 회사 캘린더, 회사 문서 위에 서면 승인 범위가 필요하고 실행 기록이 필요하고 실패를 돌볼 사람이 필요합니다.

구체적으로 자물쇠는 이렇게 생겼습니다. '이 에이전트는 이메일을 읽되, 보내지는 못한다'는 정책. 누가 언제 무엇에 손을 댔는지 남기는 기록. 이상한 동작이 잡히는 순간 작업을 멈추는 격리 공간. 집에서는 습관이 이 역할을 대신합니다. 회사에서는 습관이 대신할 수 없습니다.

속도도 이 계산에 변수를 넣습니다. Skydive가 최대 26배라는 수치를 내세우는 이유는, 빠를수록 에이전트가 내 컴퓨터에서 누르는 버튼의 총량이 늘어났기 때문이라는 뜻입니다. 버튼은 더 많이 눌리고 작업은 더 자주 돌면, 기록할 일도 그만큼 많아집니다. 자물쇠의 정밀도는 에이전트의 속도와 같은 속도로 올라가야 합니다.

![computer-agent-keys-without-locks 슬라이드 2](/assets/images/computer-agent-keys-without-locks-slide-02.webp)

## 아무도 같이 말하지 않는 두 번째 자물쇠

이번 다이제스트에는 에이전트 자물쇠 말고 한 단계 더 큰 자물쇠가 두 개 더 들어 있습니다.

첫째는 칩입니다. 연구자 Will DePue는 중국 본토에 물리적으로 있는 Nvidia Blackwell GPU가 2만 7천에서 4만 개라는 포렌식 추정치가, 엄격한 하한에 불과하다고 명확히 했습니다. 통제 대상 칩이 생각보다 훨씬 많이 쌓였다는 신호입니다. 칩은 더 이상 성능의 문제가 아니라, 국경과 허가의 문제가 됐습니다.

둘째는 데이터입니다. Meta는 저자에게 라이선스 비용을 지불하지 않고 AI 모델을 학습시키려는 목적으로, 최대 2천만 권의 종이책을 사서 스캔하는 산업 규모 운영을 계획한 것으로 알려졌습니다. 학습 데이터의 저작권이 또 하나의 자물쇠가 된 것입니다.

칩은 에이전트를 어디에 둘 수 있는지를 정하고 데이터는 에이전트가 무엇을 배울 수 있는지를 정합니다. 둘 다 에이전트의 '위치'와 '재료' 문제입니다.

칩과 데이터가 남기는 질문은 모양이 같습니다. '누가, 어디에서, 어떤 허가 아래 쓰느냐'입니다. 에이전트 자물쇠가 기업 안에서 묻는 질문이라면, 칩과 데이터 자물쇠는 국경과 산업 전체를 관통하는 질문입니다. 세 자물쇠가 동시에 생기고 있는 아침입니다.

```mermaid
flowchart TB
    N["오늘 아침 뉴스, 세 뭉치"]
    N --> A["에이전트의 손<br/>Skydive / 무료 Gemini / DeepSeek 16B"]
    N --> C["칩<br/>중국 본토 Blackwell GPU"]
    N --> D["데이터<br/>2천만 권 종이책 스캔"]
    A --> A1["에이전트 자물쇠<br/>누가, 어떤 승인 범위에서 쓰느냐<br/>승인 범위 / 감사 로그 / 격리 공간"]
    C --> C1["칩 자물쇠<br/>어디에 둘 수 있는가<br/>국경 / 허가"]
    D --> D1["데이터 자물쇠<br/>무엇을 배울 수 있는가<br/>저작권 / 학습 데이터"]
```

![computer-agent-keys-without-locks 슬라이드 3](/assets/images/computer-agent-keys-without-locks-slide-03.webp)

## 돈은 철을 쌓고 에이전트는 손만 얹는 시대

남은 뉴스는 전부 돈의 기사입니다. Nscale은 Nvidia의 금융 보증을 받아 대출을 풀고, 450억 달러 규모의 Anthropic 데이터센터 건설을 재개하려 합니다. Cloudflare는 이름이 공개되지 않은 미국의 상위 AI 기업에 7년, 86억 달러 이상 규모의 컴퓨팅 인프라를 공급하기로 했습니다. OpenAI는 텍사스 이스트랜드 카운티의 Wilks 가문 부지에 시설당 최소 40억 달러씩, 합계 최소 80억 달러가 들어가는 데이터센터 건설을 제안했습니다. 아리조나주 검사는 24/7 건설 승인이 내린 뒤에야 SpaceX의 500억 달러 규모 Colossus 3 슈퍼컴퓨팅 캠퍼스 계획의 승인 기각을 요청하고 있습니다.

네 편을 나란히 놓으면 그림은 하나입니다. 돈은 철을 쌓고 에이전트는 그 위에 손만 얹습니다. 철이 쌓이는 동안, 그 위에서 일하는 손의 규율은 아직 빈칸으로 남아 있습니다.

주목할 것은 계약 기간의 차이입니다. Cloudflare의 계약은 7년입니다. 철은 7년 단위 계약으로 쌓이는 반면, 손은 최대 26배라는 속도담으로 경쟁합니다. 두 시간대가 부딪히는 지점에서 조정되는 쪽은 늘 손일 수밖에 없습니다.

![computer-agent-keys-without-locks 슬라이드 4](/assets/images/computer-agent-keys-without-locks-slide-04.webp)

## 이번 주, 세 자물쇠를 누가 끼울지 봐야 합니다

여기까지의 뉴스는 다음 질문들을 이번 주로 넘깁니다.

중국의 Blackwell 칩 추정치가 '엄격한 하한'이었다면, 그 숫자가 언제, 어떻게 검증될지가 첫 번째입니다. 하한이 확인되면, 통제 칩의 실제 규모는 지금의 추정보다 훨씬 크게 재계산됩니다. 칩 자물쇠의 크기가 달라지는 순간입니다.

Meta의 종이책 스캔 계획이 실제로 이행될지, 아니면 저작권 소송에 걸릴지가 두 번째입니다. 데이터 자물쇠가 산업 관행으로 고정되는지, 아니면 다시 허가의 문제로 돌아가는지를 가르는 시험대입니다.

사이드로 하나 더 있습니다. 아리조나주 검사의 SpaceX Colossus 3 승인 기각 요청이 받아들여질지가 그것입니다. 초대형 캠퍼스에 지역 규제의 제동이 걸리면, 철을 쌓는 장소와 속도 자체가 다시 협상 대상이 됩니다. 권한이 지역으로 분산될수록, '어디서 돌리느냐'는 질문이 기업 의사결정의 앞자리로 갑니다.

마지막은 가장 가깝습니다. 무료 Gemini 에이전트와 Skydive가 '컴퓨터를 대신 쓰는 손'을 표준으로 정착시킬지가 핵심입니다. 표준이 굳으면, 차이는 더 이상 모델이 아니라 거버넌스로 이동합니다. 승인 범위, 실행 기록, 정책 게이트를 누가 정교하게 제공하느냐가 경쟁의 축이 됩니다.

그렇게 되면 다음 경기는 모델 발표회가 아니라 계약서와 감사 로그 안에서 열립니다.

## 자물쇠를 파는 자리는 이미 존재합니다

이 지점에서 ThakiCloud의 Paxis를 꺼내 볼 수 있습니다. Paxis는 ThakiCloud의 Agent-Native Cloud로, 정식 제품(v1.1 GA) 단계입니다. 이 뉴스가 남긴 통증을 그대로 번역해 보면 됩니다.

에이전트 실행은 격리 샌드박스에서 도는 일이고 승인 범위와 자율도(L0~L3)는 정책 게이트로 묶는 일이고 누가 무엇을 했는지는 감사 로그가 기억하는 일입니다. 작은 모델이 싼 만큼 많이 도는 아침, 어떤 작업에 어떤 모델을 쓸지는 CostRouter 같은 작업별 모델 선택의 문제로 바뀝니다. 많이 돌리는 만큼 자물쇠는 더 정밀해야 합니다. 자율도 L0~L3 척도가 존재하는 이유도 같은 맥락입니다. 자율도가 오를수록 판단은 에이전트가 하고, 확인은 정책 게이트와 감사 로그가 하게 됩니다.

칩과 데이터의 자물쇠는 한 단계 더 넓은 지형을 가리킵니다. MCP 커넥터와 스킬 마켓, 소버린·온프레미스 K8s(ai-platform) 지원은, 외부 공급에 묶이지 않고 자사 환경 안에 실행과 거버넌스를 가져다 놓는 조각들입니다. 이번 아침 뉴스가 남긴 빈자리를 채우는 형태입니다.

열쇠는 이미 도착했습니다. 칩의 자물쇠도, 데이터의 자물쇠도, 에이전트의 자물쇠도 함께 생기고 있습니다. 자물쇠를 끼울 자리는, 뉴스 한 줄마다 조금씩 준비되고 있습니다.

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [OpenAI Launches Skydive Voice-Controlled Mac Agent With Speeds Up to 26x Faster](https://huggingnews.com/ai/openai-launches-skydive-voice-controlled-mac-agent-with-speeds-up-to-26x-4f009fc7)
- HuggingNews, [Researcher Says Estimate of 27,000 to 40,000 Nvidia Blackwell Chips in China Is a Strict Underestimate](https://huggingnews.com/ai/researcher-says-estimate-of-27000-to-40000-nvidia-blackwell-chips-in-chi-a2ec4f47)
- HuggingNews, [Nscale in Talks With Nvidia for Financial Guarantee on $45B Anthropic Data Center](https://huggingnews.com/ai/nscale-in-talks-with-nvidia-for-financial-guarantee-on-45b-anthropic-dat-794d40f4)
- HuggingNews, [DeepSeek's V4.1 Flash Beats OpenAI's GPT-6.2 Sol on Computer Use With 16B Active Parameters](https://huggingnews.com/ai/deepseeks-v41-flash-beats-openais-gpt-62-sol-on-computer-use-with-16b-ac-029b6826)
- HuggingNews, [Anthropic CEO Says No AI Models Too Dangerous to Release](https://huggingnews.com/ai/anthropic-ceo-says-no-ai-models-too-dangerous-to-release-1dc2d347)
- HuggingNews, [Cloudflare Signs $8.6B AI Infrastructure Deal With Unnamed US Company](https://huggingnews.com/ai/cloudflare-signs-86b-ai-infrastructure-deal-with-unnamed-us-company-d3b1dfcc)
- HuggingNews, [Google Launches Free Gemini AI Agent to Automate Background Tasks](https://huggingnews.com/ai/google-launches-free-gemini-ai-agent-to-automate-background-tasks-99a50388)
- HuggingNews, [Meta Planned to Buy and Scan 20 Million Physical Books to Train AI Without Paying Authors](https://huggingnews.com/ai/meta-planned-to-buy-and-scan-20-million-physical-books-to-train-ai-witho-7752e575)
- HuggingNews, [Arizona AG Seeks to Block $50B SpaceX AI Center After 24/7 Build Approval](https://huggingnews.com/ai/update-arizona-ag-seeks-to-block-50b-spacex-ai-center-after-247-build-ap-fb7d5e08)
- HuggingNews, [OpenAI Plans at Least $8B for Texas Data Centers on Wilks Family Land](https://huggingnews.com/ai/openai-plans-at-least-8b-for-texas-data-centers-on-wilks-family-land-1c6f5d60)

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/computer-agent-keys-without-locks/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*
