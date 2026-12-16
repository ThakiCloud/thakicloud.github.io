---
title: "거래 이상탐지 모델에서 하루 합계를 빼자 점수가 낮아진 이유"
seo_title: "거래 이상탐지 모델에서 하루 합계를 빼자 점수가 낮아진 이유 | ThakiCloud"
seo_description: "카드와 이체 거래를 예측할 때 미래 정보가 어떻게 섞였는지, 같은 문제를 전력 수요 예측에서는 어떻게 점검했는지 살펴봅니다."
excerpt: "카드와 이체 거래를 예측할 때 미래 정보가 어떻게 섞였는지, 같은 문제를 전력 수요 예측에서는 어떻게 점검했는지 살펴봅니다."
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

오전 10시에 들어온 거래를 승인할 때 그날 저녁까지의 결제 총액을 알 수 있을까요? 거래 내역을 날짜별로 합산한 뒤 원래 행에 붙이면 오전 거래에도 저녁 결제액이 들어갑니다. 학습과 평가를 날짜로 나누더라도 이미 계산한 열에는 미래가 남습니다.

## 다시 계산한 거래 이력

초기 모델에는 당일 합계, 같은 시간대의 건수, 전체 기간에 거래한 상대방 수가 들어갔습니다. 이 조건에서 카드 거래 PR-AUC는 만점인 1에 가까웠습니다. 공개판에서는 해당 거래 시점에 알 수 있는 이력만 사용했습니다.

| 공개 전 모델 | 미래 정보가 포함된 PR-AUC |
|---|---:|
| 카드 | 0.997 |
| 전자금융 | 0.730 |

![같은 날의 뒤쪽 거래가 앞선 거래의 입력에 섞이는 과정](/tech-blog/assets/images/tabular-gbdt-fraud-and-energy-load-fig-arch.webp)

| 지표 (2024년 거래) | 카드 v0.1 | 전자금융 v0.1 |
|---|---|---|
| PR-AUC | 0.970 | 0.538 |
| ROC-AUC | 0.9988 | 0.9976 |
| 기대 보정 오차(ECE) | 0.0022 | 0.0008 |
| 오탐률 0.10%에서 재현율 | 0.790 | 0.333 |
| 오탐률 1.00%에서 재현율 | 0.965 | 1.000 |
| 오탐률 0.10% / 1.00%에서 정밀도(원천 이상 비율로 환산) | 0.956 / 0.728 | 0.250 / 0.091 |

평가 자료는 합성 거래입니다. 높은 점수가 실제 이상거래를 잘 포착한다는 뜻인지, 합성 데이터를 만든 규칙을 잘 복원했다는 뜻인지는 이 자료만으로 구별하기 어렵습니다.

## 전력 부하도 예측 시각을 먼저 정했습니다

계량기별로 15분, 1시간, 24시간 뒤의 부하를 예측했습니다. 표는 2014년 하반기 시계열 332개의 평균입니다. 미래 관측값을 쓰지 않는 단순 예측법과 비교했습니다. 아래 표의 MASE는 작을수록 오차가 작습니다.

| 예측 시점 | 모델 MASE | 기준선 MASE | ΔMASE 95% CI | 모델이 더 나쁜 계열 | 피크 F1 (모델 / 기준선) |
|---|---|---|---|---|---|
| 15분 | 0.517 | 0.675 (직전 값) | [-0.176, -0.143] | 19 / 332 | 0.788 / 0.785 |
| 1시간 | 0.628 | 1.003 (하루 전 같은 시각) | [-0.395, -0.356] | 0 / 332 | 0.716 / 0.612 |
| 24시간 | 0.784 | 1.003 (직전 값) | [-0.236, -0.202] | 6 / 332 | 0.634 / 0.613 |

세 시간 구간 모두 평균 오차가 줄었습니다. 다만 15분 예측에서는 332개 중 19개 시계열에서 단순한 방법의 오차가 더 작았습니다. 다른 계량기나 다른 계절에도 같은 차이가 나는지 보려면 그 구간을 따로 남겨 두어야 합니다.

## 공개 모델 실행 예시

카드 거래 예시는 저장소에서 만든 입력 파일로 실행합니다.

```bash
pip install lightgbm pandas
python make_example.py --kind card --out example.csv
python predict.py --kind card --csv example.csv --out scores.csv   # 무작위 행이라 점수는 의미 없음
```

전력 부하 모델에는 빈 구간 없이 15분 간격으로 정리한 최소 14일치 자료를 넣습니다.

재현 명령의 `UCI_FILE`은 UCI에서 받은 원본 파일 경로입니다.

```bash
pip install lightgbm numpy pandas
python predict.py --csv load.csv --out forecast.csv
python reproduce_eval.py --data "$UCI_FILE" --model-dir . --out eval.json
```

## 참고 자료

- [ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1)
- [ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1)
- [ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1](https://huggingface.co/ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1)
- [doi:10.24432/C58C86](https://doi.org/10.24432/C58C86)

<details markdown="1">
<summary>그림 더 보기</summary>

- [입출력 예시](/tech-blog/assets/images/tabular-gbdt-fraud-and-energy-load-fig-io.webp)
- [성능 비교](/tech-blog/assets/images/tabular-gbdt-fraud-and-energy-load-fig-bars-fraud.webp)
- [성능 비교](/tech-blog/assets/images/tabular-gbdt-fraud-and-energy-load-fig-bars-energy.webp)

</details>
