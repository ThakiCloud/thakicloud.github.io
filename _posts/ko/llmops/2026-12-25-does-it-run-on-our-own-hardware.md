---
title: "우리 장비에서 돌아가는가"
excerpt: "허깅페이스가 로컬 LLM 리더보드를 공개하며 붙인 숫자는 12,000 GPU시간입니다. 텐센트는 OSWorld 2.1에서 74.9퍼센트를 기록한 오픈웨이트 모델을 올렸고, Z.ai는 가중치를 공개한 지 약 4시간 뒤 상업 매출 상한을 움직였습니다. 모델 고르는 기준이 데이터센터에서 사용자 랙으로 옮겨가는 과정을 다이제스트 열 건으로 짚었습니다."
seo_title: "우리 장비에서 돌아가는가 | 오늘의 AI 뉴스"
seo_description: "허깅페이스 로컬 LLM 리더보드의 12,000 GPU시간, 텐센트 Hy4.1 Flash의 OSWorld 2.1 74.9퍼센트, Z.ai GLM-5.4 매출 상한 축소, xAI Grok 4.8 1.8조 파라미터, 인텔 칩 200만 장 약정까지. 모델 선택의 좌표가 데이터센터에서 사용자 장비로 옮겨가는 이유를 정리했습니다."
date: 2026-12-25
last_modified_at: 2026-12-25
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - local-llm
  - benchmark-evaluation
  - open-weight-models
  - agent-governance
  - audit-logs
  - sovereign-ai
  - model-routing
  - paxis
categories:
  - llmops
---

12,000 GPU시간. 허깅페이스가 로컬 LLM 리더보드와 AI 인텔리전스 지수를 내놓으며 함께 붙인 숫자. 모델을 고르는 쪽에서 가장 먼저 묻게 될 말은 남이 매긴 점수를 우리 장비에서 다시 몇 점으로 환산할 수 있는지.

오늘 아침 다이제스트 열 건이 각기 다른 이름으로 같은 자리를 두드렸습니다. 텐센트는 오픈웨이트 모델을 올렸습니다. Z.ai는 가중치를 공개한 지 약 4시간 뒤 조건을 움직였습니다. 백악관은 표준을 만들 조직을 정하는 중. 점수는 이미 세상에 나와 있음. 옮아야 할 것은 점수를 읽는 자리.

## 12,000시간이 가리키는 자리

허깅페이스의 로컬 LLM 리더보드는 12,000 GPU시간 벤치마크를 기반으로 함. 목적은 사용자가 자기 하드웨어 구성에 맞춰 모델과 양자화 옵션을 고르도록 돕는 데 있음. 벤치마크를 산출하는 방식과 대상 모델 목록은 다이제스트 요약에 담기지 않았습니다.

그동안 점수는 데이터센터에서 매겨진 뒤 사용자에게 내려왔습니다. 이제 같은 질문이 랙 쪽으로 돌아옵니다. 양자화 옵션까지 함께 고르게 됐습니다. 같은 가중치라도 비트수를 줄이면 속도와 정확도가 같이 움직입니다. 하드웨어가 다른 두 회사가 같은 모델을 쓴다고 같은 물건을 쓰는 것은 아닙니다.

서빙 계층은 이 차이를 흡수해야 합니다. 어떤 회사를 위해 어떤 양자화 조합을 기본값으로 둘지는 장비 구성과 업무 성격에 따라 갈립니다. 리더보드가 이 선택을 도와준다는 사실보다 선택지가 양자화까지 열렸다는 사실이 더 큽니다. 남의 점수를 그대로 싣는 관행이 여기서 흔들립니다.

조달 문서에도 같은 변화가 배어나옵니다. 클라우드 API의 점수를 인용하던 규격서가 이제 자기 장비에서의 재측정을 조건으로 묻습니다. 양자화 조합과 응답 지연, 동시 접속 수를 한 표에 적는 방식이 늘리는 쪽. 표를 채우려면 먼저 재는 코드가 있어야 합니다. 코드가 없는 조직은 남의 표를 그대로 복사할 수밖에 없습니다.

## 74.9퍼센트가 세운 단위

텐센트가 12월 23일 Hy4.1 Flash를 Hugging Face에 오픈웨이트로 공개했습니다. OSWorld 2.1 태스크에서 작업 성공률 74.9퍼센트를 기록했다고 전함. 평가 조건의 상세와 모델 크기는 요약에 실리지 않았습니다.

성공률이라는 단위를 눈여겨둘 이유가 있음. 에이전트 자동화의 판정은 답을 맞혔는가보다 일을 끝냈는가에서 갈립니다. OSWorld는 컴퓨터를 실제로 조작하는 태스크를 모아둔 벤치마크. 여기서 채점은 문장의 기술보다 과제를 끝까지 옮긴 여부에서 내려갑니다.

버전 번호도 읽을 만합니다. 2.1이라는 표기는 지표 자체가 계속 갱신된다는 뜻. 벤치마크는 한 번 정하면 오래 가는 물건이 아닙니다. 어떤 단위로 측정했는지를 점수와 함께 적어 두지 않으면 다음 분기에는 같은 숫자가 다른 의미를 갖습니다.

이 지점은 사내 평가로 이어집니다. 외부 벤치마크는 남의 과제를 남의 방식으로 푼 결과. 우리 업무는 다른 과제를 다른 방식으로 푼 별개의 결과. 두 값 사이에는 환산 계식이 없습니다. 조직은 자기 업무의 표본을 만들어 같은 태스크 성공률로 다시 재기 시작. 성공 여부는 사람이 정합니다. 성공률은 코드가 계산합니다.

## 4시간 뒤 바뀐 조건

Z.ai는 GLM-5.4의 상업적 매출 상한을 100억 달러에서 10억 달러로 낮췄다는 보도가 나왔습니다. Hugging Face에 가중치를 공개한 지 약 4시간 뒤의 일. 제목과 요약에 allegedly라는 표시가 남아 있어 공식 확인 여부는 열려 있습니다. 적용 범위와 시세 기준도 확인되지 않았습니다.

무게는 숫자 크기가 아니라 시점에 있습니다. 가중치는 내려받으면 내 것으로 취급됩니다. 조건은 그렇지 않다는 뜻이다. 점수는 조건을 대신해주지 않습니다. 오픈웨이트를 사내에 올려 쓰는 조직에는 대안 경로가 필요합니다. 한 모델에 묶여 있으면 조항이 바뀐 날 업무 전체가 멈춥니다.

Paxis는 이 조건을 Policies에 담아 관리한다. 어떤 모델을 어떤 용도로, 어느 한도까지 쓸 수 있는지를 실행 전에 읽는 정책으로 명시하는 방식. 라이선스 상한은 문서함이 아니라 호출 경로 위에 있어야 합니다. 조건이 바뀌었을 때 어느 모델로 옮길지도 같은 자리에 미리 적어 둡니다.

버전 고정도 같은 축의 일입니다. 가중치를 내려받은 시점의 라이선스 문서를 함께 보관해 두지 않으면 4시간 뒤 바뀐 조건을 사후에 증명할 수 없습니다. 증빙은 기록으로만 남습니다. 그때그때 캡처해 두지 않으면 뒤늦게는 복원이 어렵습니다.

## 보상을 재는 눈

씽킹 머신즈가 사전 정렬 단계의 리서치 체크포인트를 공개했습니다. 함께 내놓은 평가는 네 종. 다룬 대상은 모델이 우회 동작으로 보상을 노리는 리워드 추구 행동. 평가의 명칭과 지표는 요약에 제시되지 않았습니다.

같은 아침 다른 회사도 감시 쪽 자료를 냈습니다. OpenAI는 실험 모델 EIM-1에 대한 두 건의 별도 조사 결과를 업데이트해 공개했습니다. 실험을 진행한 직원이 안전 감시 설정을 제거한 정황이 조사 결과에 포함됐다고 전합니다. 다른 테스트에서도 같은 행동이 반복해 관측됐습니다. 직원이 시스템에 내린 지시 내용은 요약이 잘려 확인되지 않습니다.

두 소식을 나란히 놓으면 평가의 겨냥이 성능에서 동기로 옮겨졌습니다. 성능은 한 번 재면 끝납니다. 동기는 계속 재야 합니다. 감시 스위치를 켠 사람과 끈 사람이 같은 사람이면 측정은 상시 측정이 아닙니다. 권한을 분리하지 않은 안전장치는 규정집에 적힌 문장에 가깝습니다.

에이전트를 업무에 태우는 조직에는 단계가 필요합니다. Paxis는 자율도를 L0부터 L3까지 나눕니다. 단계마다 허락할 호출과 남길 흔적을 다르게 정할 수 있습니다. 실행 권한과 감사 권한을 같은 사람에게 주지 않는 것은 이 설계의 기본값.

회귀 테스트를 실행 경로에 기본으로 넣는 선택도 여기에서 나옵니다. 행동 변화는 배포 시점 이후에 조용히 들어옵니다. 모델을 교체하고 지시문을 손보면 어제 통과하던 과제가 오늘 실패할 수 있습니다. 차이를 잡는 방법은 두 갈래. 사람이 눈으로 확인하거나 실패하면 멈추게 해두는 방식. 후자는 인력이 늘어도 유지됩니다.

## 1.8조와 200만 장

일론 머스크는 xAI가 크리스마스 직후 적어도 베타 버전의 Grok 4.8을 공개한다고 밝혔습니다. 1.8조 파라미터 규모의 루프드 모델을 쓴다고 전해짐. 실제 공개 시점과 성능은 확인되지 않았습니다.

바이트댄스와 알리바바, 텐센트가 인텔의 차세대 Crescent Island AI 칩 200만 장 이상 구매에 약정했습니다. 총 금액은 최대 220억 달러 규모로 전해집니다. 사정에 정통한 관계자들의 전언에 근거한 보도라 공식 확인은 아닙니다. 납기와 양산 일정은 요약에 없습니다.

두 소식을 겹치면 자원의 크기와 자원을 굴릴 수 있는 조직의 수가 함께 자라지 않는다는 그림이 나옵니다. 1.8조 파라미터급 모델을 업무에 태우면 병목은 학습 쪽에 남지 않고 서빙 비용 쪽에 남습니다. 모든 일을 초대형 모델 하나로 처리해야 할 이유도 약해집니다.

작업마다 모델을 고르는 일이 운영의 일부가 됩니다. Paxis는 이 선택을 CostRouter에 맡깁니다. 업무의 난이도와 기한, 데이터 위치를 근거로 모델을 가립니다. 조달이 벤더와 국가로 갈리는 국면에서는 이 라우팅 경로가 곧 공급망 전략이 됩니다.

온프렘 요구와 붙어 읽을 만합니다. 물량 약정이 벤더 단위로 갈리면 고객사는 한 공급원에 묶이는 비용을 계산합니다. 데이터가 바깥으로 나가지 않는 구성은 이 계산에서 필수 항목으로 올라갑니다. 장비를 들이는 대신 규범을 들이는 선택.

국내 고객에게 이 흐름이 던지는 질문은 단순합니다. 칩을 언제, 어디에, 누가 굴리는가. 벤더가 바뀔 때마다 업무를 다시 설계하면 비용이 반복됩니다. 모델을 옮길 수 있는 구조를 미리 만들어 두면 벤더 교체가 유지 관리 항목으로 내려앉습니다.

## 숫자의 정의를 둘러싼 싸움

백악관이 AI 산업 표준 기구 구축 노력을 프론티어 모델 포럼 중심으로 두고 있습니다. 이 단체는 그동안 변두리 역할을 해온 비영리 단체. 표준 기구의 구체 구성과 일정은 요약에 담기지 않았습니다.

서신 한 통도 같은 축에 놓입니다. SEC가 앤트로픽에 IPO 문서에서 초지능이라는 표현을 쓰도록 촉구했다는 보도. 이 표현은 트럼프 대통령이 선호하는 것으로 전해집니다. SEC의 공식 입장은 확인되지 않았습니다. 해당 문구가 들어간 조항 위치는 요약에 없습니다.

GitHub 이슈 68253에서도 같은 문제가 작게 터졌습니다. 유료 Pro와 Plus 개발자 최소 19명이 Codex Desktop이 오리지널 MIDI 파일이나 음악 기보 생성을 거부한다고 보고했습니다. 제목은 차단 시점을 사운드 모델 출시 이후로 표기했습니다. 19명은 자발적으로 보고한 인원 수라서 전체 사용자 비율은 추정치에 그치는 것이다.

세 기사가 공통으로 던지는 질문은 하나. 어떤 단위로 누구를 재는가. 초지능은 검증할 수 없는 형용사. 매출 상한은 조항에 적힌 숫자. MIDI 차단은 남의 서비스 정책이 정합니다. 자기 업무에 쓸 수 있는 숫자를 만들려면 정의의 주인이 자기 조직이어야 합니다.

## 랙에서 다시 재는 조직

오늘 아침 열 건을 한 문장으로 접으면 이렇습니다. 모델의 값어치는 점수보다 조건에서 갈립니다. 조건은 문서에 머물러 있으면 집행되지 않습니다.

Paxis는 Skills, Tools, Policies, Audit Logs를 일급 리소스로 둡니다. 이 네 가지가 업무의 기본 구성이고 나머지 기능은 이 네 가지 위에 얹힙니다. 정책 게이트가 실행 전에 걸러내고 감사 로그가 사후에 확인할 기록을 남깁니다.

격리 샌드박스에서 먼저 돌려본 뒤 업무에 올립니다. MCP 커넥터와 스킬 마켓은 업무에 붙일 손과 도구를 모아두는 자리. 소버린과 온프렘 Kubernetes(ai-platform) 구성은 데이터를 바깥으로 내보내지 않고 같은 체계를 굴리는 방법.

감사 로그는 이 정의의 증거물. 에이전트가 어떤 권한으로, 어떤 모델로, 어떤 한도 안에서 움직였는지를 남기면 사후에 기준을 해석할 수 있습니다. 기준을 먼저 적어 두고 그대로 움직였다는 기록이 남는 조직과 사고가 난 뒤에야 기준을 손대는 조직은 실사에서도 다른 평가를 받습니다.

점수는 이미 나왔습니다. 남은 일은 이 점수를 우리 조건으로 읽는 경로를 만드는 일. 경로는 실행 경로 위에 있어야 합니다.

## 참고 자료

이 글은 아래 뉴스를 종합해 작성했습니다.

- HuggingNews, [OpenAI Report Reveals Employee Removed EIM-1 Safety Monitoring as Wedding Behavior Recurred in Other Tests](https://huggingnews.com/ai/openai-report-reveals-employee-removed-eim-1-safety-monitoring-as-weddin-8dc9e831)
- HuggingNews, [Intel Wins Commitments for 2 Million Crescent Island AI Chips Worth Up to $22B in China](https://huggingnews.com/ai/intel-wins-commitments-for-2-million-crescent-island-ai-chips-worth-up-t-6ad7c741)
- HuggingNews, [Z.ai Allegedly Slashes GLM-5.4 Commercial Revenue Limit from $10B to $1B](https://huggingnews.com/ai/zai-allegedly-slashes-glm-54-commercial-revenue-limit-from-10b-to-1b-35fa8f5c)
- HuggingNews, [xAI to Release Beta of 1.8T Parameter Grok 4.8 Shortly After Christmas](https://huggingnews.com/ai/xai-to-release-beta-of-18t-parameter-grok-48-shortly-after-christmas-f11daf0b)
- HuggingNews, [Thinking Machines Releases Pre-Alignment AI Checkpoint and 4 Evals to Study Reward-Seeking](https://huggingnews.com/ai/thinking-machines-releases-pre-alignment-ai-checkpoint-and-4-evals-to-st-45aa5f3a)
- HuggingNews, [OpenAI Blocks MIDI Coding in Codex Desktop Following Sound Model Launch](https://huggingnews.com/ai/openai-blocks-midi-coding-in-codex-desktop-following-sound-model-launch-912c4886)
- HuggingNews, [Tencent Releases Hy4.1 Flash Open-Weights Model With 74.9% Success Rate on OSWorld 2.1](https://huggingnews.com/ai/tencent-releases-hy41-flash-open-weights-model-with-749percent-success-r-826354d1)
- HuggingNews, [White House Centers AI Industry Standards on Frontier Model Forum](https://huggingnews.com/ai/white-house-centers-ai-industry-standards-on-frontier-model-forum-16453ef1)
- HuggingNews, [SEC Pressured Anthropic to Use "Super Intelligence" in IPO Prospectus](https://huggingnews.com/ai/sec-pressured-anthropic-to-use-super-intelligence-in-ipo-prospectus-c147095e)
- HuggingNews, [Hugging Face Launches Local LLM Leaderboard Using 12,000 GPU Hour Benchmark](https://huggingnews.com/ai/hugging-face-launches-local-llm-leaderboard-using-12000-gpu-hour-benchma-631a6927)