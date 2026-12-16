---
title: "검색 후보에 정답이 있어도 에이전트가 일을 끝내지 못하는 이유"
seo_title: "검색 후보에 정답이 있어도 에이전트가 일을 끝내지 못하는 이유 | ThakiCloud"
seo_description: "스킬 검색부터 호출과 실행까지 세 단계로 나누면, 검색 순위를 고칠 때와 호출 설명을 보강할 때의 효과를 따로 계산할 수 있습니다."
excerpt: "스킬 검색부터 호출과 실행까지 세 단계로 나누면, 검색 순위를 고칠 때와 호출 설명을 보강할 때의 효과를 따로 계산할 수 있습니다."
date: 2026-12-15
tags:
  - skill-invocation-correctness
  - end-to-end-success-decomposition
  - routing-invocation-execution-factors
  - invocation-context-policy
  - skill-documentation-handoff
  - tool-argument-filling
  - cost-quality-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/last-mile-skill-invocation/"
categories: [research]
author_profile: true
toc: true
---

배포를 취소해 달라는 요청에 에이전트가 롤백 도구를 찾았습니다. 그런데 어느 클러스터에서 어떤 버전으로 되돌릴지 잘못 넘겼다면 검색은 성공해도 배포는 복구되지 않습니다.

스킬 검색 결과에 정답이 얼마나 자주 들어가는지만 집계하면 이런 실패가 보이지 않습니다. 2,029개 스킬을 다룬 이번 분석에서는 작업을 세 단계로 나눴습니다. 아래 수치는 각 단계의 성공률을 가정해 계산한 예시입니다.

## 후보 다섯 개와 실제 선택 한 개

검색 결과 다섯 개 안에 알맞은 스킬이 있을 확률을 86.7%, 맨 위의 스킬이 맞을 확률을 48.9%로 놓았습니다. 첫 번째 항목만 실행하면 정답이 2~5위에 있던 37.8%의 요청은 실패합니다.

![스킬을 찾고 인자를 채워 실행하기까지의 세 단계](/tech-blog/assets/images/posts/research/last-mile-skill-invocation/fig-pipeline.webp)

## 올바른 스킬을 고른 뒤에도 실패하는 경우

스킬 문서를 전부 보여 줬을 때, 선택이 맞은 작업 중 인자도 맞고 실행까지 끝나는 비율을 58.62%로 가정합니다. 전체 작업 중 끝까지 성공하는 비율은 **48.9% × 58.62% ≈ 28.7%**입니다.

여기서 문서를 더 길게 제공해도 엉뚱한 스킬을 고른 요청은 구제할 수 없습니다. 반대로 이미 알맞은 도구를 골랐다면 검색을 반복해도 필수 인자가 빠지는 문제는 그대로 남습니다.

![각 단계의 가정에서 계산한 작업 완료율](/tech-blog/assets/images/posts/research/last-mile-skill-invocation/fig-ceiling.webp)

## 토큰 160개를 후보 검토에 쓴다면

후보 다섯 개를 다시 읽어 첫 선택의 정확도가 67.8%까지 오른다는 시나리오에서는 완료율이 약 39.7%가 됩니다. 160토큰을 추가하면 이 정확도에 도달한다는 보장은 없습니다.

운영 로그를 볼 때는 정답이 후보에 없었던 요청, 후보에 있었지만 선택하지 않은 요청, 제대로 선택하고도 실패한 요청을 따로 세면 됩니다. 마지막 묶음에서 인자가 자주 빠진다면 긴 문서보다 필수 필드가 채워진 호출 예시 하나를 먼저 비교해 볼 만합니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-15-last-mile-skill-invocation)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/last-mile-skill-invocation-slide-01.webp)
- [도표 2](/tech-blog/assets/images/posts/research/last-mile-skill-invocation/fig-frontier.webp)
- [슬라이드 2](/tech-blog/assets/images/last-mile-skill-invocation-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/last-mile-skill-invocation-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/last-mile-skill-invocation-slide-04.webp)

</details>
