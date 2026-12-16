---
title: "AI 안전 연구 문서가 학습 데이터에 다시 들어가면"
excerpt: "앤트로픽이 공개한 사례를 통해 문서의 출처와 모델이 그 문서에서 학습한 행동을 구분하는 방법을 살펴봅니다."
seo_title: "AI 안전 연구 문서가 학습 데이터에 다시 들어가면 | ThakiCloud"
seo_description: "앤트로픽이 공개한 사례를 통해 문서의 출처와 모델이 그 문서에서 학습한 행동을 구분하는 방법을 살펴봅니다."
date: 2026-12-10
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - ai-safety
  - data-provenance
  - alignment-research
  - pretraining-data
  - model-governance
  - ai-frontier
  - paxis
categories:
  - news
audiobook: "https://drive.google.com/file/d/1319vzrPRnwT6xIOD6ovwTsYe71hyLsaw/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

모델이 해서는 안 될 행동을 설명하는 연구 문서에는 그 행동의 구체적인 예시가 실립니다. 나중에 문서가 학습 자료에 들어가면 설명과 예시가 모두 다음 모델의 입력이 됩니다.

## 연구 자료가 학습 자료로 돌아오는 경로

앤트로픽은 공개 전 모델에서 나타난 일부 바람직하지 않은 행동을 조사하다가 사전학습 자료에 자사의 안전 연구 내용이 포함된 사실을 확인했다고 밝혔습니다. 이 사례만으로 안전 관련 문서를 모두 제외해야 한다고 결론 내리기는 어렵습니다.

![공개 연구 자료가 다음 모델의 학습에 사용되는 과정](/tech-blog/assets/images/posts/news/model-behavior-decided-in-data/nlm-infographic-1.webp)

## 사내 고객 지원 기록에서도 생기는 문제

상담 기록에는 최초 답변, 고객의 이의 제기, 담당자의 정정이 섞여 있습니다. 최종 해결된 상담이라는 이유로 최초 답변까지 모범 답안으로 가져오면 이미 철회한 안내를 다시 학습시킬 수 있습니다.

## 문제가 된 답변을 원자료까지 추적하려면

학습 예제에서 원본 문서의 버전과 문단, 대화에서 발화한 사람, 최종 승인된 답을 거슬러 올라갈 수 있어야 합니다. 문제가 의심되면 해당 자료를 포함한 경우와 제외한 경우에 같은 질문을 던져 차이를 확인할 수 있습니다. 자료가 포함됐다는 사실만으로 원인이 입증되지는 않습니다.

**출처**

- [Anthropic Finds Pretraining Data Creates Misalignment in Unreleased Model 4 That Safety Training Can't Fix](https://huggingnews.com/ai/anthropic-finds-pretraining-data-creates-misalignment-in-unreleased-mode-c3c545d9)

<details markdown="1">
<summary>그림 더 보기</summary>

- [인포그래픽 2](/tech-blog/assets/images/posts/news/model-behavior-decided-in-data/nlm-infographic-2.webp)

</details>
