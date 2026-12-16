---
title: "GPT-6.3 Astra의 24시간 작업, 비용은 어디서 늘어날까"
excerpt: "응답 속도와 작업 시간 한도가 함께 늘었습니다. 장시간 실행하는 에이전트의 비용을 계산할 때는 재시도와 대기 시간을 구분해야 합니다."
seo_title: "GPT-6.3 Astra의 24시간 작업, 비용은 어디서 늘어날까 | ThakiCloud"
seo_description: "응답 속도와 작업 시간 한도가 함께 늘었습니다. 장시간 실행하는 에이전트의 비용을 계산할 때는 재시도와 대기 시간을 구분해야 합니다."
date: 2026-12-14
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - ai-agent
  - autonomous-agent
  - agent-orchestration
  - inference-cost
  - gpt-6-3-astra
  - enterprise-ai
  - agent-governance
  - model-routing
categories:
  - agentops
audiobook: "https://drive.google.com/file/d/19NA3T4QaL_8QA_4SsYPhtd_TnuST59sE/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/from-seconds-to-hours-agent-race-unit-change/"
---

OpenAI가 발표한 GPT-6.3 Astra의 두 수치는 서로 다른 질문에 답합니다. 서빙 속도 25% 향상은 같은 양의 출력을 얼마나 빨리 받는지에 관한 수치입니다. 최대 24시간은 한 작업을 얼마나 오래 맡길 수 있는지를 나타냅니다.

## 코드 수정 한 건에 걸리는 시간

에이전트가 코드를 읽고 패치를 만든 뒤 테스트 결과를 기다린다고 해 보겠습니다. 토큰을 생성하는 동안에는 빠른 모델이 유리합니다. 테스트 서버가 빌드를 끝내는 시간은 모델을 바꿔도 그대로입니다.

가령 생성에 10분, 테스트에 20분이 걸리던 작업이라면 생성 속도가 25% 빨라져도 전체 시간은 30분에서 28분으로 줄어듭니다. 다른 조건을 고정한 계산 예입니다.

![모델 응답 속도와 작업 실행 시간의 차이](/tech-blog/assets/images/posts/news/from-seconds-to-hours-agent-race-unit-change/nlm-infographic-1.webp)

## 오래 실행할수록 비싸지는 작업

테스트가 실패할 때마다 저장소를 다시 읽고 같은 명령을 반복하면 시도 횟수만큼 입력과 출력이 늘어납니다. 반면 외부 작업을 기다리는 동안 호출을 멈추는 방식이라면 경과 시간이 길어져도 모델 사용량은 거의 늘지 않을 수 있습니다.

그래서 장시간 작업의 비용을 비교할 때는 완료한 수정 건수로 총비용을 나눕니다. 중도에 포기한 작업과 실패한 재시도에 든 비용도 분자에 넣어야 합니다.

## 다음 날 아침에 이어서 일할 수 있는가

야간 작업에는 예산 한도와 함께 멈출 조건이 필요합니다. 같은 테스트가 같은 이유로 반복해서 실패하면 마지막 변경분과 오류를 저장하고 중단하도록 정할 수 있습니다. 아침에 남아 있어야 하는 것은 실행 시간 기록과 함께 검토 가능한 패치, 통과한 테스트, 해결하지 못한 오류입니다.

**출처**

- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/from-seconds-to-hours-agent-race-unit-change-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/from-seconds-to-hours-agent-race-unit-change-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/from-seconds-to-hours-agent-race-unit-change-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/from-seconds-to-hours-agent-race-unit-change-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/from-seconds-to-hours-agent-race-unit-change/nlm-infographic-2.webp)

</details>
