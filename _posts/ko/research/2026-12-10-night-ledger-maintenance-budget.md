---
title: "스킬 설명을 고칠까, 평가 문제를 늘릴까"
seo_title: "스킬 설명을 고칠까, 평가 문제를 늘릴까 | ThakiCloud"
seo_description: "스킬 2,229개를 검색하는 환경에서 같은 예산을 설명 수정과 평가 사례 갱신에 나눠 썼을 때의 차이를 비교했습니다."
excerpt: "스킬 2,229개를 검색하는 환경에서 같은 예산을 설명 수정과 평가 사례 갱신에 나눠 썼을 때의 차이를 비교했습니다."
date: 2026-12-10
tags:
  - overnight-token-budget-allocation
  - harness-self-maintenance
  - marginal-return-frontier
  - skill-description-evolution
  - retrieval-index-rebuild
  - gold-case-refresh
  - prompt-self-editing
  - self-evolving-agent-harness
  - cost-quality-frontier
  - sra-bench
  - bm25-routing
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/night-ledger-maintenance-budget/"
categories: [research]
author_profile: true
toc: true
---

검색 순위가 어제와 그대로라면 밤새 색인을 다시 만든 비용으로 무엇을 얻었을까요? 문서와 설정이 같은 BM25 검색기는 다시 색인해도 같은 질문에 같은 결과를 돌려줍니다.

## 검색 결과를 바꾸는 작업과 오류를 찾는 작업

스킬 설명을 고치면 검색에 쓰이는 단어가 바뀝니다. 정답이 표시된 평가 질문을 갱신하면 기존 평가에서 놓친 실패를 찾을 수 있습니다. 어느 질문에서 실패했는지 이미 아는 팀과 아직 모르는 팀은 시간 배분이 달라질 수밖에 없습니다.

![스킬 설명 수정과 평가 사례 갱신에 투입한 예산별 결과](/tech-blog/assets/images/posts/research/night-ledger-maintenance-budget/fig1.webp)

## 63개 질문으로 비교한 결과

스킬 2,229개와 질문 63개를 고정하고 검색 방식을 BM25로 통일했습니다. 두 작업에 쓸 수 있는 2,604토큰을 다섯 가지 비율로 나눴습니다. 절반씩 배정한 조합에서 평가 점수가 18.89%포인트 올라 개선 폭이 가장 컸습니다.

편집과 갱신은 미리 정한 규칙으로 처리했습니다. 검색 결과는 직접 확인했지만 토큰 비용은 글자 수와 가정한 단가에서 계산했습니다. 같은 색인을 다시 만드는 것만으로는 점수가 오르지 않았습니다.

![두 작업 사이의 예산 배분에 따른 점수 변화](/tech-blog/assets/images/posts/research/night-ledger-maintenance-budget/fig2.webp)

## 절반씩 나누는 규칙이 오래가지 않는 이유

이번 비교에서는 고칠 수 있는 항목이 일곱 개로 제한됐습니다. 한쪽에 예산을 더 줘도 손볼 항목이 먼저 소진되면 반대쪽에 쓰는 편이 유리해집니다. 자동 편집 모델을 실제로 돌릴 때의 비용과 오류율도 별도로 확인해야 합니다.

다음 작업을 정할 때는 아직 원인을 모르는 실패와 수정 대기 중인 설명을 따로 세어 보세요. 두 목록의 크기가 달라졌다면 예산을 나누는 비율도 달라져야 합니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-10-night-ledger-maintenance-budget)

<details markdown="1">
<summary>그림 더 보기</summary>

- [도표 1](/tech-blog/assets/images/posts/research/night-ledger-maintenance-budget/fig3.webp)

</details>
