---
title: "Why fraud detection scores fell when we removed daily totals"
seo_title: "Why fraud detection scores fell when we removed daily totals | ThakiCloud"
seo_description: "A transaction at 10 a.m. inherited purchases made that evening. Rebuilding the features revealed how much the evaluation depended on future events."
excerpt: "A transaction at 10 a.m. inherited purchases made that evening. Rebuilding the features revealed how much the evaluation depended on future events."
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
permalink: /en/research/tabular-gbdt-fraud-and-energy-load/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/tabular-gbdt-fraud-and-energy-load/"
---

A daily total looks harmless in a spreadsheet. Join it back to every transaction on that date and a model scoring a morning purchase can see how the customer spent the rest of the day.

![How later transactions leak into an earlier prediction](/tech-blog/assets/images/tabular-gbdt-fraud-and-energy-load-fig-arch-en.webp)

## Rebuilding the transaction history

The early LightGBM models also used counts over a complete time interval and distinct counterparties across the full dataset. Card PR-AUC approached one under those conditions.

| Pre-release model | PR-AUC with leakage |
|---|---:|
| Card | 0.997 |
| Electronic banking | 0.730 |

The released versions restrict transaction history to information available at scoring time. At a fixed false positive rate, the table shows how many flagged transactions a reviewer might face and how many anomalies the model catches.

| Metric (2024 transactions) | Card v0.1 | Electronic banking v0.1 |
|---|---|---|
| PR-AUC | 0.970 | 0.538 |
| ROC-AUC | 0.9988 | 0.9976 |
| Expected calibration error (ECE) | 0.0022 | 0.0008 |
| Recall at 0.10% false positives | 0.790 | 0.333 |
| Recall at 1.00% false positives | 0.965 | 1.000 |
| Precision at 0.10% / 1.00% false positives (source prevalence) | 0.956 / 0.728 | 0.250 / 0.091 |

These transactions are synthetic. A model may learn the rules used to generate anomalies, so real transaction histories would be needed to estimate performance in a bank.

## The same timing problem in a meter reading

We forecast electricity demand 15 minutes, one hour and 24 hours ahead across 332 series from the second half of 2014. The comparison uses simple forecasts available at each cutoff. Lower MASE means smaller scaled errors. The count of losing series shows how often the average hides a worse forecast for an individual meter.

| Horizon | Model MASE | Baseline MASE | ΔMASE 95% CI | Series where model lost | Peak F1 (model / baseline) |
|---|---|---|---|---|---|
| 15 minutes | 0.517 | 0.675 (last observation) | [-0.176, -0.143] | 19 / 332 | 0.788 / 0.785 |
| 1 hour | 0.628 | 1.003 (same time yesterday) | [-0.395, -0.356] | 0 / 332 | 0.716 / 0.612 |
| 24 hours | 0.784 | 1.003 (last observation) | [-0.236, -0.202] | 6 / 332 | 0.634 / 0.613 |

## Running the released examples

```bash
pip install lightgbm pandas
python make_example.py --kind card --out example.csv
python predict.py --kind card --csv example.csv --out scores.csv   # Random example rows have no meaningful scores
```

```bash
pip install lightgbm numpy pandas
python predict.py --csv load.csv --out forecast.csv
python reproduce_eval.py --data "$UCI_FILE" --model-dir . --out eval.json
```

## Sources and further reading

- [Thaki-Fraud-Card-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1)
- [Thaki-Fraud-EFin-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1)
- [Thaki-EnergyLoad-Forecaster-v0.1](https://huggingface.co/ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1)
- [doi:10.24432/C58C86](https://doi.org/10.24432/C58C86)
