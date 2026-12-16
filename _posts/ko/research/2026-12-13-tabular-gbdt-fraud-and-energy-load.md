---
title: "이상거래 탐지 모델에서 미래 정보를 빼고 다시 평가했습니다"
seo_title: "이상거래 탐지 모델에서 미래 정보를 빼고 다시 평가했습니다 | ThakiCloud"
seo_description: "같은 오탐률에서 카드 거래와 계좌 이체의 탐지율은 79.0%와 33.3%였습니다. 전력 부하 예측에서도 시간 순서를 지켜 기준 모델과 비교했습니다."
excerpt: "같은 오탐률에서 카드 거래와 계좌 이체의 탐지율은 79.0%와 33.3%였습니다. 전력 부하 예측에서도 시간 순서를 지켜 기준 모델과 비교했습니다."
date: 2026-12-13
tags:
  - tabular
  - lightgbm
  - gbdt
  - anomaly-detection
  - fraud-detection
  - synthetic-data
  - time-series-forecasting
  - load-forecasting
  - data-leakage
  - baseline
permalink: /ko/research/tabular-gbdt-fraud-and-energy-load/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/tabular-gbdt-fraud-and-energy-load/"
---

오전 10시 거래를 심사할 때 그날 오후의 결제 내역은 알 수 없습니다. 그런데 하루가 끝난 뒤 집계한 통계를 오전 거래에 붙이면 모델은 미래 정보를 보고 답을 맞힙니다. 학습용과 평가용 데이터를 날짜로 나눠도 집계를 먼저 했다면 이 문제가 남습니다.

## 카드 결제와 계좌 이체

두 LightGBM 모델에서 미래 정보가 섞인 입력을 제거한 뒤 2024년 합성 거래로 평가했습니다. 정상 거래의 0.10%를 잘못 경고하도록 기준을 맞추면 카드 이상거래는 79.0%, 전자금융 이상거래는 33.3%를 찾았습니다. 두 모델 모두 ROC-AUC는 0.99를 넘지만 실제로 허용할 오탐률을 정하면 차이가 큽니다.

| 지표 (2024년 거래) | 카드 v0.1 | 전자금융 v0.1 |
|---|---|---|
| PR-AUC | 0.970 | 0.538 |
| ROC-AUC | 0.9988 | 0.9976 |
| 기대 보정 오차(ECE) | 0.0022 | 0.0008 |
| 오탐률 0.10%에서 재현율 | 0.790 | 0.333 |
| 오탐률 1.00%에서 재현율 | 0.965 | 1.000 |
| 오탐률 0.10% / 1.00%에서 정밀도(원천 이상 비율로 환산) | 0.956 / 0.728 | 0.250 / 0.091 |

합성 데이터에서 높은 점수를 얻어도 실제 금융 사고를 같은 비율로 탐지한다고 볼 수 없습니다. 데이터 생성 규칙을 학습했을 가능성이 남습니다.

## 전력 부하를 한 시간 뒤까지 예측한다면

별도로 공개한 전력 모델은 15분 간격의 계량기 기록을 사용합니다. 한 시간 뒤 부하를 예측할 때 오차 지표인 MASE는 전날 같은 시각의 값을 쓰면 1.003, 모델을 쓰면 0.628이었습니다. 이 지표는 작을수록 좋습니다.

| 예측 시점 | 모델 MASE | 기준선 MASE | ΔMASE 95% CI | 모델이 더 나쁜 계열 | 피크 F1 (모델 / 기준선) |
|---|---|---|---|---|---|
| 15분 | 0.517 | 0.675 (직전 값) | [-0.176, -0.143] | 19 / 332 | 0.788 / 0.785 |
| 1시간 | 0.628 | 1.003 (하루 전 같은 시각) | [-0.395, -0.356] | 0 / 332 | 0.716 / 0.612 |
| 24시간 | 0.784 | 1.003 (직전 값) | [-0.236, -0.202] | 6 / 332 | 0.634 / 0.613 |

## 참고 자료

- [Thaki-Fraud-Card-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1)
- [Thaki-Fraud-EFin-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1)
- [Thaki-EnergyLoad-Forecaster-v0.1](https://huggingface.co/ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1)
- [UCI 전력 데이터](https://doi.org/10.24432/C58C86)
