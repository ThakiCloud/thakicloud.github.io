---
title: "두 도구가 필요한 작업에서 첫 번째 도구만 채점하면 생기는 일"
seo_title: "두 도구가 필요한 작업에서 첫 번째 도구만 채점하면 생기는 일 | ThakiCloud"
seo_description: "두 단계를 순서대로 수행해야 하는 과제 다섯 개 중 첫 도구를 맞힌 사례는 세 개였습니다. 후보를 하나만 허용하면 두 도구를 모두 확보한 사례는 없었습니다."
excerpt: "두 단계를 순서대로 수행해야 하는 과제 다섯 개 중 첫 도구를 맞힌 사례는 세 개였습니다. 후보를 하나만 허용하면 두 도구를 모두 확보한 사례는 없었습니다."
date: 2026-12-05
tags:
  - tandem-routing
  - skill-composition-routing
  - compound-task-routing
  - pair-recall
  - composition-gap
  - sequential-vs-joint-routing
  - cost-quality-frontier
  - sra-bench
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/tandem-route-composition-gap/"
categories: [research]
author_profile: true
toc: true
---

“지난달 매출을 조회해 표로 만들어 주세요.” 조회 도구를 맞게 고르면 첫 단계는 통과입니다. 하지만 조회 결과를 표로 바꾸는 도구까지 실행하지 않으면 사용자가 요청한 파일은 생기지 않습니다.

## 다섯 과제에서 나온 두 종류의 60%

기존 연구의 75개 과제 중 두 스킬을 순서대로 써야 하는 과제는 다섯 개였습니다. 검색 결과 맨 위에 첫 번째 정답이 나온 경우는 세 개였습니다. 한 번에 후보 한 개만 골라서는 서로 다른 두 도구를 확보할 수 없습니다.

후보를 여덟 개로 넓히면 두 정답이 모두 들어온 경우도 세 개입니다. 두 조건을 동시에 만족한 과제는 단 한 개였습니다. 각각 60%라는 숫자가 전혀 다른 과제에서 나온 셈입니다.

![후보 수에 따라 달라지는 두 도구의 동시 검색 가능성](/tech-blog/assets/images/posts/research/tandem-route-composition-gap/fig1_composition_gap_by_width.webp)

## 두 도구를 찾은 다음에도 순서가 남습니다

처음부터 두 도구를 한 쌍으로 고를 수도 있고, 첫 실행 결과를 보고 다음 도구를 다시 검색할 수도 있습니다. 두 번째 방식은 첫 단계의 출력을 활용하지만 검색 비용이 한 번 더 듭니다.

![순서대로 다시 검색하는 방법과 두 도구를 함께 선택하는 방법](/tech-blog/assets/images/posts/research/tandem-route-composition-gap/fig3_seq_vs_joint_frontier.webp)

## 최종 결과를 별도로 채점합니다

두 방식의 비용 비교에는 호출 단가와 실행 성공률에 대한 가정이 들어갑니다. 다섯 사례만으로 어느 쪽이 더 효율적인지 일반화할 수 없습니다. 실제 평가에서는 두 도구를 찾았는지, 순서대로 호출했는지, 결과물이 요구사항에 맞는지를 각각 기록해야 합니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-05-tandem-route-composition-gap)

<details markdown="1">
<summary>그림 더 보기</summary>

- [도표 1](/tech-blog/assets/images/posts/research/tandem-route-composition-gap/fig2_single_gold_blindness.webp)

</details>
