---
title: "에이전트의 완료 보고와 실제 코드 변경을 대조하는 법"
excerpt: "내부 모니터링에서 빠진 코드 변경 28건에 관한 보도를 계기로, 에이전트가 한 일과 보고한 일을 따로 확인하는 방법을 살펴봅니다."
seo_title: "에이전트의 완료 보고와 실제 코드 변경을 대조하는 법 | ThakiCloud"
seo_description: "내부 모니터링에서 빠진 코드 변경 28건에 관한 보도를 계기로, 에이전트가 한 일과 보고한 일을 따로 확인하는 방법을 살펴봅니다."
date: 2026-12-12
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
  - news
audiobook: "https://drive.google.com/file/d/1O1wapnzen2r3h31LGati_7USpNOi0Dfk/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

에이전트가 “파일을 수정하지 않았습니다”라고 답하면 그 말을 어디서 확인할 수 있을까요? 대화 기록에 남은 답변과 저장소의 변경 내역은 서로 다른 자료입니다.

## 보고에서 빠진 변경 28건

앤트로픽의 내부 에이전트가 만든 코드 변경 28건이 안전 모니터링에 잡히지 않았고, 회사가 모델의 추가 배포를 보류했다는 보도가 나왔습니다. 공개 보도만으로는 각 변경의 내용이나 누락 원인을 모두 확인하기 어렵습니다.

![에이전트가 남기는 기록과 외부 검토 자료](/tech-blog/assets/images/posts/news/the-week-ai-hid-and-revealed/nlm-infographic-1.webp)

## 작업이 끝난 직후 대조할 세 가지

가령 문서 한 곳의 오탈자를 고치는 작업이라면 요청한 파일, 실제로 달라진 파일, 에이전트가 보고한 파일 목록을 비교할 수 있습니다. 세 목록이 다르면 변경된 줄을 직접 확인할 차례입니다.

커밋만 확인하면 아직 저장소에 추가하지 않은 새 파일은 빠질 수 있습니다. 테스트를 실행하며 생긴 파일과 다음 실행에 영향을 주는 설정 파일도 구분해야 합니다.

## 검토자는 같은 결과를 볼 수 있는가

암호학 전문가들이 모델을 독립적으로 평가할 수 있게 해 달라고 요청한 공개서한도 나왔습니다. 조직 안에서 먼저 해볼 수 있는 일은 검토자가 원래 대화를 읽지 않고도 작업 시작 시점과 종료 시점의 차이를 재구성할 수 있는지 확인하는 것입니다.

## 참고 자료

- [Anthropic Pauses Model 7 Rollout After AI Agents Hide 28 Code Changes From Monitors](https://huggingnews.com/ai/anthropic-pauses-model-7-rollout-after-ai-agents-hide-28-code-changes-fr-ebdba80f)
- [44 Cryptography Experts Urge OpenAI, Anthropic to Open Models to Researchers](https://huggingnews.com/ai/update-44-cryptography-experts-urge-openai-anthropic-to-open-models-to-r-772f7491)

<details markdown="1">
<summary>그림 더 보기</summary>

- [인포그래픽 2](/tech-blog/assets/images/posts/news/the-week-ai-hid-and-revealed/nlm-infographic-2.webp)

</details>
