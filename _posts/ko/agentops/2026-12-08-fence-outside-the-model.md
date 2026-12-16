---
title: "안전성 평가에서 138건이 0건으로 줄었다는 결과를 읽는 법"
excerpt: "Goodfire가 공개한 Kimi용 모니터의 평가 범위와 정상 요청을 잘못 막는 문제를 함께 살펴봅니다."
seo_title: "안전성 평가에서 138건이 0건으로 줄었다는 결과를 읽는 법 | ThakiCloud"
seo_description: "Goodfire가 공개한 Kimi용 모니터의 평가 범위와 정상 요청을 잘못 막는 문제를 함께 살펴봅니다."
date: 2026-12-08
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
audiobook: "https://drive.google.com/file/d/1FrmduwWVvZHdwdcL8uFTV0W-MEd9Cw8I/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

Goodfire는 Kimi K3.1 Pro용 안전 모니터를 적용한 뒤 기존 평가에서 확인한 문제 사례 138건이 같은 시험에서 더는 나타나지 않았다고 발표했습니다. 모델 가중치는 그대로였습니다.

## 무엇을 비교했나

모델만 사용할 때와 별도 모니터를 함께 사용할 때의 응답을 비교한 결과입니다. 서비스 운영자는 모델 버전이 같더라도 어떤 모니터를 사용했는지에 따라 최종 응답이 달라질 수 있다는 점을 고려해야 합니다.

![공개 평가의 대상과 서비스에서 추가로 살펴볼 항목](/tech-blog/assets/images/posts/news/fence-outside-the-model/nlm-infographic-1.webp)

## 0건이라는 숫자의 범위

기존 시험을 모두 통과했다는 사실은 그 시험에 포함된 요청에 한정됩니다. 새로운 언어나 다른 업무 분야의 요청까지 같은 결과가 나온다고 볼 근거는 부족합니다.

## 거절하지 말아야 할 질문도 함께 평가합니다

정상적인 업무 요청을 잘못 거절하면 사용자는 질문을 다시 쓰거나 담당자에게 넘겨야 합니다. 배포 검토에서는 기존 문제 사례의 재발 건수와 정상 요청의 거절률을 같은 버전에서 비교합니다. 검토가 필요한 응답을 사람이 처리하는 데 걸린 시간도 함께 기록하면 운영 부담을 추산할 수 있습니다.

**출처**

- [Goodfire Safety Monitors Cut Kimi K3.1 Pro Universal Jailbreaks From 138 to 0](https://huggingnews.com/ai/goodfire-safety-monitors-cut-kimi-k31-pro-universal-jailbreaks-from-138-243a4857)

<details markdown="1">
<summary>그림 더 보기</summary>

- [인포그래픽 2](/tech-blog/assets/images/posts/news/fence-outside-the-model/nlm-infographic-2.webp)

</details>
