---
title: "검색 결과 1위와 2위가 비슷할 때만 LLM에 다시 묻는 방법"
seo_title: "검색 결과 1위와 2위가 비슷할 때만 LLM에 다시 묻는 방법 | ThakiCloud"
seo_description: "스킬 2,029개 중 하나를 고르는 과정에서 두 번째 모델의 호출을 줄이려면, 첫 선택을 얼마나 자주 바로잡는지부터 알아야 합니다."
excerpt: "스킬 2,029개 중 하나를 고르는 과정에서 두 번째 모델의 호출을 줄이려면, 첫 선택을 얼마나 자주 바로잡는지부터 알아야 합니다."
date: 2026-12-08
tags:
  - router-cascade
  - hybrid-skill-routing
  - direct-llm-tool-calling
  - uncertainty-gated-escalation
  - router-agreement
  - cost-quality-frontier
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/second-opinion-router-cascade/"
categories: [research]
author_profile: true
toc: true
---

‘배포 상태 확인’과 ‘배포 이력 확인’이 비슷한 점수로 검색됐습니다. 반면 ‘비용 보고서 내려받기’는 다른 후보보다 점수가 훨씬 높습니다. 둘 중 한 요청에만 언어 모델을 추가로 쓴다면 어느 쪽이 나을까요?

## 검색 점수 차이를 기준으로 요청을 나눕니다

첫 번째 검색기가 매긴 1위와 2위의 점수 차이가 작거나 1위 점수가 최소 기준에 미치지 못하면 언어 모델에 선택을 맡깁니다. 둘 중 어느 조건에도 걸리지 않으면 원래 결과를 사용합니다.

![점수가 비슷한 요청만 두 번째 모델로 보내는 절차](/tech-blog/assets/images/posts/research/second-opinion-router-cascade/fig1-cascade-flow.webp)

## 추가 호출이 오히려 정답을 바꿀 때

두 번째 모델이 틀린 답을 바로잡은 건수에서 맞는 답을 오답으로 바꾼 건수를 빼야 순효과를 알 수 있습니다. 두 모델의 일치율만 보면 둘 다 같은 잘못된 도구를 선택한 경우가 가려집니다.

가령 추가로 검토한 100건에서 오답 12건을 고쳤어도 맞았던 답 9건을 망쳤다면 순증은 3건입니다. 이때 개선 한 건당 추가 호출은 약 33회입니다.

![두 방식이 같은 답과 다른 답을 내는 경우](/tech-blog/assets/images/posts/research/second-opinion-router-cascade/fig3-block-accuracies.webp)

## 임계값을 정하기 위한 비교

이번 연구는 점수 차이 기준 아홉 가지와 최소 점수 조건의 사용 여부를 조합해 18가지 설정을 제안했습니다. 비용과 정확도 변화는 가정을 두고 계산했으며 운영 환경에서 검증한 결과는 없습니다.

먼저 저장한 요청에 두 방식을 모두 적용해 점수 차이별로 순효과를 구하면 됩니다. 추가 호출이 늘어도 바로잡는 건수가 늘지 않는 구간부터는 검토 범위를 넓힐 이유가 줄어듭니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-08-second-opinion-router-cascade)

<details markdown="1">
<summary>그림 더 보기</summary>

- [도표 1](/tech-blog/assets/images/posts/research/second-opinion-router-cascade/fig2-quality-tent.webp)

</details>
