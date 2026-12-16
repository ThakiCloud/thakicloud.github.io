---
title: "스킬 2,229개의 검색 품질을 높인 두 가지 수정"
seo_title: "스킬 2,229개의 검색 품질을 높인 두 가지 수정 | ThakiCloud"
seo_description: "BM25 검색 실험에서 스킬 설명과 오래된 정답 라벨을 함께 고쳤을 때 평가 점수 변화가 가장 컸습니다. 실제 운영 비용은 측정하지 않았습니다."
excerpt: "BM25 검색 실험에서 스킬 설명과 오래된 정답 라벨을 함께 고쳤을 때 평가 점수 변화가 가장 컸습니다. 실제 운영 비용은 측정하지 않았습니다."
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

## 검색기가 보는 정보부터 확인했습니다

단어 일치도에 따라 문서를 정렬하는 BM25로 스킬 2,229개를 검색했습니다. 고정된 질문 63개로 설명 수정, 색인 재구축, 정답 라벨 갱신, 시스템 프롬프트 수정의 효과를 비교했습니다.

검색할 텍스트가 그대로라면 같은 색인을 다시 만들어도 순위는 바뀌지 않습니다. 반면 스킬 설명에 사용자가 실제로 쓰는 말이 들어가면 일치하는 단어가 달라집니다.

## 점수 상승을 해석할 때 주의할 점

비교한 설정 중 설명 수정과 라벨 갱신에 예산을 절반씩 배정한 경우 평가 지표가 18.89%포인트 올랐습니다. 라벨을 고치면 검색 결과가 그대로여도 채점이 달라집니다. 이 상승폭 전부를 검색기 자체의 개선으로 해석할 수 없습니다.

검색은 CPU에서 실행했습니다. 유지보수 작업은 정해진 규칙으로 모사했고 비용은 가정한 토큰 단가로 계산했습니다. 실제 LLM을 호출하는 운영 환경이나 벡터 검색을 함께 쓰는 시스템에서는 다시 검증해야 합니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-10-night-ledger-maintenance-budget)
