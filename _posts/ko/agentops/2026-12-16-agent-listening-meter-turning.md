---
title: "에이전트는 듣고 있다. 미터는 돌아간다"
excerpt: "이번 주, 세 곳의 문을 무료 배경 에이전트로 열었고 먼저 도착한 것은 기능이 아니라 청구서와 브레이크등이었습니다. 에이전트 시대의 희소 자원은 모델이 아니라 '가만히 있는 시간'의 비용과 감사입니다."
seo_title: "에이전트는 듣고 있다, 미터는 돌아간다. 상시 AI의 두 가지 숨은 비용"
seo_description: "구글의 무료 배경 에이전트, 한국의 Modu AI, OpenAI Skydive의 2.7시간 $500 소진, 애플의 프라이버시 브레이크. '항상 거기 있음'의 숨은 비용을 이번 주 뉴스로 읽습니다."
date: 2026-12-16
last_modified_at: 2026-12-16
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
audiobook: "https://drive.google.com/file/d/1RvFcu2jTJDQl-53eo_qYXDefYMVOLWc-/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/agent-listening-meter-turning/"
---

이번 주 AI 뉴스를 읽으면 한 가지가 먼저 눈에 들어옵니다. 에이전트가 '가만히 있는 시간'까지 일하기 시작했다는 것입니다. 그리고 그 시간에 먼저 도착한 것은 청구서와 브레이크등이었습니다. 구글이 7개월 새 세 번째 소비자용 AI 어시스턴트를 무료로 냈고 한국 정부가 5,200만 명에게 무료 에이전트를 건넸으며, OpenAI의 데스크톱 에이전트는 가장 빠른 모드에서 $500 한도를 2.7시간 만에 태웠습니다. 문은 무료인데 미터는 멈추지 않는, 그런 주였습니다.

## 세 곳의 문, 전부 무료

구글이 AI 앱에 'Agent' 탭을 넣고 백그라운드 작업을 주도적으로 실행하는 도구를 공개했습니다. 7개월 새 세 번째 소비자용 어시스턴트이고 가격은 무료입니다. 사용자가 시키지 않아도 스스로 백그라운드에서 일을 찾아 실행한다는 점이 핵심입니다. 여기서 주목할 단어는 '무료'와 '백그라운드'입니다. 소비자 쪽으로 문이 무료와 상시로 열리기 시작하면, 기업 쪽은 '우리 에이전트는 어디에서, 얼마를, 어떻게 쓰나'를 더 정밀하게 물어야 하는 처지가 됩니다. 무료에 익숙해진 사용자는 기업이 에이전트에 쓰는 비용을 당연한 지출로 여기지 않습니다. 같은 작업에 더 많은 비용을 쓰는 조직은, 그 이유를 설명할 기록을 갖춰야 합니다.

한국 정부는 12월 15일 Modu AI를 공식 출시했습니다. 인구 약 5,200만 명에게 AI 에이전트 접근을 무료로 주는, 국가 규모로 문이 열린 것입니다. 공공이 에이전트를 기본 인프라처럼 배포하기 시작하면, '에이전트가 있는지'는 더 이상 차별점이 아닙니다. 남은 질문은, 그 에이전트가 내 데이터를 어디에서 다루는지, 그리고 그 행동을 누가 책임지는가입니다. 어디서 돌리는지에 대한 답, 곧 실행 환경의 주권이 이 출시의 다음 장이 될 가능성이 큽니다.

OpenAI의 데스크톱 에이전트 Skydive는 '가만히 있는 상태'의 의미를 조용히 바꿨습니다. 이 에이전트는 작업을 수행하는 동안에만 소모하지 않습니다. 대기하며 듣고 있는 동안에도 ChatGPT와 Codex가 공유하는 사용량 풀에서 토큰이 빠져나갑니다. '항상 거기 있음'은 이제 실제로 비용을 쓰는 실행 상태가 되었습니다.

세 곳의 문을 같은 주에 열었다는 것은, 질문이 뒤집혔다는 뜻입니다. 논쟁의 초점은 이제 '에이전트가 올 것인가'가 아닙니다. 움직이지 않는 에이전트의 상태가 얼마를 쓰는지, 그리고 그것이 무엇을 했는지를 누가 어떤 기록으로 증명할 수 있는가. 그것이 이번 주의 진짜 논점인 셈입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/agent-listening-meter-turning/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 어둠에서 도는 미터

청구서가 먼저 도착했습니다. Skydive의 가장 빠른 모드에서는 $500 Pro 한도가 2.7시간 만에 소진된 사례가 보고됐습니다. 그리고 이 에이전트는 화면이 조용할 때도 소모를 멈추지 않는 구조인 것입니다. 대기하며 듣는 동안에도 공용 풀에서 토큰이 나가는 것이죠. '듣는 것'이라는 행위 하나에 가격이 붙은 것입니다.

2.7이라는 숫자를 기억해야 할 이유는 방향입니다. 지금까지 개인의 AI 지출은 대화 건수에 비례했습니다. 앱을 열고 답을 받고 미터가 멈추는 등식이었죠. 백그라운드 에이전트는 이 등식을 바꿉니다. 신호를 기다리는 시간에도 미터가 돌아가고 대기 시간이 길수록 비용이 쌓입니다. 상시 트래픽이 되는 순간, 요금은 '얼마나 켜져 있었나'의 문제가 됩니다.

여기서 '가만히 있음'을 두 가지로 나눠 보면 더 선명합니다. 첫째는 버스트입니다. 가장 빠른 모드에서 일을 열심히 할 때, 미터가 빠르게 돌아 $500이 2.7시간 만에 사라지는 현상입니다. 둘째는 베이스라인입니다. 화면은 조용히 대기하며 듣는 동안, 공유 풀에서 조금씩 빠져나가는 현상입니다. 버스트는 눈에 보여서 경계할 수 있습니다. 베이스라인은 뉴스가 되지 않기 때문에, 소리 없이 쌓입니다. 두 가지가 공존하는 시대의 에이전트 총지출은, '얼마나 버스트가 됐는가'에 '얼마나 오래 베이스라인이 계속됐는가'를 더한 값입니다.

업계 지출은 이미 그 방향으로 움직이고 있습니다. OpenAI의 GPT-6.3 Astra는 출시 3일 만에 AI 지출의 9%를 차지했고 2026년 출시 모델 가운데 11위에 올랐습니다. Perplexity에서는 사용자가 직접 고르는 비율이 Anthropic의 Claude보다 2.5배였고 외부 사용량은 2,000억 토큰을 넘어섰습니다. 새 모델이 3일 만에 지출의 9%를 삼키는 세상에서, '어떤 작업을 어떤 모델에 돌릴 것인가'는 더 이상 분기별 판단으로 둘 수 있는 문제가 아닙니다. 모델 선택이 실행 지점의 문제, 곧 원가의 문제가 된 것입니다. 사용자가 직접 2.5배를 고른다는 것은 발로 투표한 결과라는 뜻이기도 합니다. 워크플로가 한 모델에 묶여 있다면, 다음 Astra는 곧 다음 청구서의 가격표가 됩니다.

미터의 다른 쪽에는 공급 병목이 보입니다. Bloomberg 보도에 따르면 Anthropic은 데이터센터 인프라 파트너 Nscale의 이자 일부를 부담하기로 했습니다. AI 랩이 데이터센터 기업의 금융 비용을 직접 짊어지는, 흔히 보기 어려운 약정입니다. GPU 수급이 얼마나 단단한 병목인지를, 그리고 추론을 실행할 자리가 얼마나 비싸졌는지를 보여주는 장면입니다. GPU는 장기 계약이 되고 그 이자까지 랩이 나눠 갖는 시대가 되었습니다. '어디서, 어떻게 추론을 돌릴지'는 이제 실행 환경의 설계 문제입니다. 에이전트가 상시적으로 돌면, 이 원가 구조가 곧 요금표가 됩니다.

결국 '가만히 있는 에이전트'의 비용은 엔지니어링 변수입니다. 대기 중인 에이전트가 무엇을 하고 있는지, 어떤 모델로, 얼마를 쓰고 있는지 모른다면 미터는 어둠에서 도는 것입니다. 청구서가 어둠에서 오는 순간, 어둠을 밝히는 장치가 함께 필요해지는 것입니다.

## 브레이크등도 같은 주에 켜졌다

브레이크등도 같은 주에 켜졌습니다. 애플은 Apple Watch용 AI 도구인 Siri Recap과 Live Rewind의 공개 출시를 무기한 연기했습니다. 두 도구의 역할은 사용자의 대화를 전사하고 요약하는 것이었습니다. 개인 시계 위에서 상시 청취와 기록이 프라이버시 우려에 부딪혀 멈춘 것입니다. '듣고 있는 동안 무엇을 듣는가'라는 질문에, 한 대형사는 '일단 멈춤'이라는 답을 냈습니다. 소비자 장치는 멈췄지만 기업 환경에서는 이 질문이 멈추지 않습니다. 권한과 감사라는 형태로 되살아나기 때문입니다. 기업에서 '듣는 에이전트'는 곧 모니터링과 보고로 이어집니다. 누가 어떤 데이터를, 어떤 목적으로 듣게 하는지, 그 승인 기록이 남아야 합니다.

가장 흥미로운 브레이크는 OpenAI 스스로가 제안한 것입니다. OpenAI는 모델 능력을 제한할 권한을 가진 연방 AI 기관의 신설을 제안했고 Sam Altman CEO와 Greg Brockman 대표는 화요일 의회와 행정부를 만나 이 문제를 논의했습니다. 한도를 가장 빨리 태우는 벤더가 규제자를 제안한 장면입니다. 단일 사건으로 보면 역설이고, 이번 주 전체 맥락으로 보면 자기 고백에 가깝습니다. '항상 켜져 있는' 에이전트는 한 회사 내부의 규칙만으로는 다스리기 어려운 지점을 이미 통과했다는 뜻이니까요. 국가 수준에서 능력 제한이 제도화되면, 조직 안에서도 '어떤 모델까지, 어떤 작업에 쓸 수 있는가'를 정책으로 정해 두는 계층이 필요해집니다.

이번 주의 두 번째 교훈은, '주장'과 '실제'가 별개의 것이라는 점입니다. 독립 테스트에서 DeepSeek V4.1 Flash는 회사 자체 주장보다 최대 16.5점 낮게 나왔습니다. 독립 평가 기관 Artificial Analysis가 매긴 종합 점수는 41점이고, Terminal-Bench 4.1에서는 53%, 다른 Terminal 계열 벤치마크에서는 30%를 기록했습니다. 에이전트가 터미널에서 실제로 일을 해내는 능력은, 광고된 수치보다 조용히 낮은 것입니다. 터미널을 다루는 일은 바로 기업이 에이전트에 맡기는 일입니다. 그래서 이 격차는 업무 자동화의 이야기가 됩니다. Tyler Satchel Orden 연구자는 OpenAI가 Beal 추측 해결을 주장한 사전저널에 대해, 증명 검증 소프트웨어가 논문이 제시한 논증과 다른 논증을 승인했다고 보고했습니다. 결과가 '통과' 표시를 받았다고 해서, 그것이 우리가 의도한 것을 확인해 준 것은 아닙니다. 검증 도구가 확인한 것이 무엇이었는지를, 사람이 다시 확인해야 하는 상황이 된 것입니다. 에이전트가 업무를 대신할수록, '대신해서 한 일'을 감사할 장치가 업무와 같은 속도로 따라와야 합니다.

모델은 더 커지고 에이전트는 더 빨리 상시화되지만 신뢰의 간극은 스스로 닫히지 않습니다. 간극을 닫는 방식도 이번 주에 드러났습니다. '무엇을 했는지'를 기록으로, '얼마를 썼는지'를 미터로 보여주는 순간에야 닫히는 것입니다.

## 에이전트에게 필요한 것은 더 큰 엔진이 아니라 미터

이번 주 뉴스를 한 문장으로 모으면, 업계가 '가만히 있는 에이전트'를 대량 출시했지만 그것을 다스릴 장치는 아직 부족하다는 것입니다. 무료 문, 상시 청취, 2.7시간의 청구서, 무기한 연기, 제안된 규제자, 검증기가 통과시킨 다른 논증. 이 여섯 가지는 모두 같은 결을 가진 사건입니다. 실행은 앞서 나갔고 다스림은 그 자리에 없습니다.

ThakiCloud의 Agent-Native Cloud Paxis(정식 제품 v1.1)는 바로 그 빈 자리에 놓입니다. 이곳에서 '가만히 있는 상태'는 관리 대상인 셈입니다. 자율도를 L0에서 L3까지 단계로 나누고 에이전트는 정책 게이트 안에서만 움직입니다. 듣기, 대기, 백그라운드 실행도 모두 정책으로 묶인 행위가 되는 것이죠. 무엇이 실행됐는지는 감사 로그에 남지, 모델의 기억에 남지 않는다. Skills, Tools, Policies, Audit Logs가 일급 리소스로 관리되는 구조라서, '무엇을 했는가'라는 질문에 기록으로 답할 수 있다.

미터 문제는 실행 지점에서 다뤄진다. CostRouter가 작업마다 모델을 고른다. 작은 모델로 끝낼 작업을 가장 빠른 모드의 큰 모델로 돌리지 않고, 대기 중이라는 이유로 토큰을 태우지도 않는다. 2.7시간의 청구서가 반복되지 않도록, 모델 선택을 실행의 단위에서 조절하는 것이다. 실행은 격리된 샌드박스 안에서 이루어져, 에이전트가 기대하지 않은 행동을 하더라도 그 행동이 미치는 범위는 미리 정해진다.

애플이 멈춘 질문과 한국이 연 문 사이에는 '데이터가 어디에서 다루어지나'가 놓여 있다. 밖으로 내보내면 안 되는 데이터가 있다면, Paxis는 소버린 또는 온프레미스 Kubernetes 위에서 실행할 수 있다. 회사 데이터가 어떤 환경에서 처리되는지를 고객 스스로 정할 수 있다는 뜻이다. 이번 주의 브레이크등은 에이전트 시대의 속도를 늦추는 신호가 아니다. 방향이 '관리 가능한 에이전트'로 넘어가고 있다는 표시다. 청구서, 프라이버시, 검증되지 않는 주장. 이 세 가지는 모두 미터가 보이는 순간에 풀리는 셈입니다. 그래서 에이전트 시대에 먼저 지어야 할 것은 미터가 보이는 자리입니다. 이번 주에 배운 것은 에이전트의 성능을 키우는 법이 아닙니다. 에이전트가 가만히 있는 시간에도 책임을 지우는 법입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/agent-listening-meter-turning/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [OpenAI Skydive Exhausts $500 Pro Weekly Allowance in 2.7 Hours on Fastest Mode](https://huggingnews.com/ai/update-openai-skydive-exhausts-500-pro-weekly-allowance-in-27-hours-on-f-42847e0d)
- HuggingNews, [Proof-Checker Validated Different Argument Than OpenAI's Beal Conjecture Paper, Researcher Says](https://huggingnews.com/ai/proof-checker-validated-different-argument-than-openais-beal-conjecture-a50b1f50)
- HuggingNews, [OpenAI's GPT-6.3 Astra Takes 9% of AI Spend in Three Days, Ranking 11th Among 2026 Releases](https://huggingnews.com/ai/openais-gpt-63-astra-takes-9percent-of-ai-spend-in-three-days-ranking-11-4e95d97a)
- HuggingNews, [Anthropic to Cover Part of Data Center Firm's Interest Payments](https://huggingnews.com/ai/anthropic-to-cover-part-of-data-center-firms-interest-payments-2ae19a70)
- HuggingNews, [DeepSeek V4.1 Flash Falls Up to 16.5 Points Short of Company Claims in Independent Tests](https://huggingnews.com/ai/deepseek-v41-flash-falls-up-to-165-points-short-of-company-claims-in-ind-f4f4cc45)
- HuggingNews, [OpenAI Proposes Federal AI Agency With Power to Cap Model Capabilities](https://huggingnews.com/ai/openai-proposes-federal-ai-agency-with-power-to-cap-model-capabilities-36d59ef4)
- HuggingNews, [Google Launches Gemini Agent as Third Consumer AI Assistant in Seven Months](https://huggingnews.com/ai/google-launches-gemini-agent-as-third-consumer-ai-assistant-in-seven-mon-b5b74c26)
- HuggingNews, [South Korea Launches Free Modu AI Agents for 52 Million Citizens](https://huggingnews.com/ai/south-korea-launches-free-modu-ai-agents-for-52-million-citizens-c05b97ee)
- HuggingNews, [Apple Indefinitely Delays Watch AI Listening Tools After Privacy Concerns](https://huggingnews.com/ai/apple-indefinitely-delays-watch-ai-listening-tools-after-privacy-concern-5d983d4d)