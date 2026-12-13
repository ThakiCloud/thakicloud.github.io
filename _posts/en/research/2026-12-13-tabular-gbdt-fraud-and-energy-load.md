---
title: "Two Anomaly Baselines We Released With Lower Scores, and a Load Forecaster: Three LightGBM Tabular Models"
seo_title: "Thaki-Fraud-Card/EFin-GBDT-v0.1 and Thaki-EnergyLoad-Forecaster-v0.1: three LightGBM tabular models evaluated on time-based splits"
seo_description: "ThakiCloud released three LightGBM tabular models on 2026-11-01. Two synthetic financial-transaction anomaly baselines dropped from PR-AUC 0.997 to 0.970 and from 0.730 to 0.538 once features that saw the future were removed. The load forecaster beat simple baselines on MASE at all three horizons on the second half of 2014."
excerpt: "We released two synthetic financial-transaction anomaly baselines and one electricity load forecaster. All three were evaluated on time-based splits, and the anomaly models lowered their own scores by removing features that saw the future. Here is what we measured and what we did not."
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

If you have built an anomaly model on transaction data, you have probably seen a validation score so good that it made you nervous. If you forecast power or equipment load, someone has probably asked whether your model really beats "just use the last value." This post is for data scientists and ML engineers who build and evaluate models on tabular data, meaning structured data in rows and columns.

On 2026-11-01 ThakiCloud released three LightGBM models on Hugging Face under Apache-2.0: two baselines that score anomaly labels in synthetic financial-transaction data, and one model that forecasts the electricity load of a single meter 15 minutes, 1 hour and 24 hours ahead. The short version is that the value of these models is in how they were evaluated, not in high scores. All three were evaluated on time-based splits. The two anomaly models dropped from PR-AUC 0.997 to 0.970 and from 0.730 to 0.538 when we removed features that looked at the future. We released the lower-scoring versions.

Below we cover what each model takes and returns, how we split the data for evaluation, and the limitations the model cards state themselves.

- [ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-Card-GBDT-v0.1)
- [ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Fraud-EFin-GBDT-v0.1)
- [ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1](https://huggingface.co/ThakiCloud/Thaki-EnergyLoad-Forecaster-v0.1)

## All three are LightGBM models that run without a GPU

All three models were trained with LightGBM, a gradient-boosted decision tree (GBDT) library in which each new tree reduces the error left by the trees before it. The weights are a single text file. Running them needs little more than `lightgbm`, `pandas` and `numpy`.

| Model | Task | Input | Output | Training data |
|---|---|---|---|---|
| Thaki-Fraud-Card-GBDT-v0.1 | Anomaly-label classification for card authorizations | Transaction CSV in the dataset schema | Per-transaction anomaly score | AI-Hub synthetic data |
| Thaki-Fraud-EFin-GBDT-v0.1 | Anomaly-label classification for electronic funds transfers (interbank) | Transaction CSV in the dataset schema | Per-transaction anomaly score | AI-Hub synthetic data |
| Thaki-EnergyLoad-Forecaster-v0.1 | Short-term load forecasting for one meter | 15-minute kW time series | kW at 15 min, 1 h and 24 h ahead | UCI public data |

![The two anomaly models take earlier transactions of the same account or card and return a per-transaction anomaly score. The load model takes at least 14 days of 15-minute kW history and returns kW at three horizons.](/assets/images/tabular-gbdt-fraud-and-energy-load-fig-io-en.webp)
*Input and output formats of the three models. The scores in the figure are example values that show the format, not measurements.*

The two anomaly models were trained on AI-Hub dataset 71925, "Synthetic financial transaction and user-pattern data for anomaly detection." It is **synthetic** data derived from pseudonymized 2021 to 2024 source data. Both model cards call themselves a "Synthetic Financial Transaction Anomaly Detection Baseline" and state plainly that they are not fraud detection systems. They have never seen a real bank's or card issuer's data, so their scores mean nothing on production traffic.

The load model was trained on *ElectricityLoadDiagrams20112014* from the UCI Machine Learning Repository (Artur Trindade, CC BY 4.0): 15-minute electricity use for 370 Portuguese customers from 2011 to 2014.

## The anomaly baselines lost points when we removed future information

In transaction anomaly detection, the most useful signals come from the past behaviour of the account or card: how many hours since the last transaction, how much larger than the usual amount, whether the counterparty is new. These history features are easy to get wrong. A feature that should only look at the past can end up seeing later transactions on the same day, or statistics over the whole period.

According to the model cards, the internal pre-release version did exactly that. It used same-day totals, same-slot counts and whole-period counterparty fan-in as features. The card model reached PR-AUC 0.997 and the EFin model 0.730. That version was not released, and the cards list those as "retracted" numbers.

![The retracted version used features that saw later transactions: same-day totals, same-slot counts and whole-period counterparty fan-in. Released v0.1 uses only strictly earlier (date, hour) slots.](/assets/images/tabular-gbdt-fraud-and-energy-load-fig-arch-en.webp)
*History-feature scope in the retracted version versus released v0.1. Source: the two model cards.*

Released v0.1 follows one rule. A transaction's history features use only that entity's transactions in **strictly earlier (date, hour) slots**. The data gives no order inside an hour slot, so same-slot rows never count as past. Features built this way are called point-in-time features: they use only information that was actually available at the moment of prediction.

The cards list three checks run inside the training job.

- **Causality**: features of rows before 2023-01-01 and before 2024-01-01 do not change when later rows are appended (0 changed cells). The same check on the retracted feature set flags `h_counter_fanin`.
- **Reproducibility**: building the features twice gives the same SHA-256.
- **Inference**: reloading the released `model.txt` and `feature_schema.json` reproduces the training-job predictions with a max absolute difference of 0.0.

## Evaluated on 2024 transactions, and not a sealed test

The split is by time. The models were trained on transactions before 2023-07-01, with early stopping chosen on July to December 2023 (card: 151 iterations, EFin: 73). They were then refit on everything before 2024 with that iteration count. Scores come from 2024 transactions: 469,902 for card (16,394 positives) and 1,431,700 for EFin (6,636 positives).

The cards say the 2024 window is "not a sealed test" because it was looked at in earlier experiments on the same dataset. Read the numbers below as reported hold-out numbers.

![The EFin model beats a one-line amount rule (0.392) but sits far below the card model. Retracted scores include future information and are not a valid reference.](/assets/images/tabular-gbdt-fraud-and-energy-load-fig-bars-fraud-en.webp)
*PR-AUC on 2024 transactions. Retracted scores are shown for reference only. Source: the two model cards.*

| Metric (2024 transactions) | Card v0.1 | EFin v0.1 |
|---|---|---|
| PR-AUC | 0.970 | 0.538 |
| ROC-AUC | 0.9988 | 0.9976 |
| Expected calibration error (ECE) | 0.0022 | 0.0008 |
| Recall at 0.10% FPR | 0.790 | 0.333 |
| Recall at 1.00% FPR | 0.965 | 1.000 |
| Precision at 0.10% / 1.00% FPR (rescaled to source prevalence) | 0.956 / 0.728 | 0.250 / 0.091 |

PR-AUC is the area under the precision-recall curve. It separates models better than ROC-AUC when positives are rare. Expected calibration error measures how far the model's probabilities are from the observed positive rate.

Precision is reported two ways because the synthetic data inflates prevalence: 2.7% in the source becomes 3.69% for card, and 0.10% becomes 0.387% for EFin. Rescaled to source prevalence, EFin precision falls sharply. At 0.10% FPR it goes from 0.608 at synthetic prevalence to 0.250.

## High scores most likely mean the generator's rules were recovered

The cards also say what the scores reflect. For the card model, two of the four label types are recovered with recall 1.00 from single-transaction columns, which points to rule-based label generation. For the EFin model, every positive label has an amount above KRW 1,500,000, and the single rule `amount > 1,500,000` alone reaches PR-AUC 0.392 on the same 2024 rows.

Both cards reach the same conclusion. High scores here mostly mean the model recovered the generator's rules. They are not evidence of skill on real fraud. The cards also say not to use the models to block, flag or score real customers.

So where are they useful? We see two uses. One is a baseline for teams studying anomaly detection on the same AI-Hub data. The other is the point-in-time feature code (`fraud_features.py`) and the way it is checked. It is also a worked example of how much future-information leakage inflates a score on the same rows.

## The load forecaster beat simple baselines at every horizon

The load model is three models, one per horizon. From each top-of-hour origin (minute 0) it forecasts load in kW 15 minutes, 1 hour and 24 hours ahead. It needs at least 14 days (1,344 rows) of history. Inputs and target are divided by the trailing 7-day mean at the origin, and the output is multiplied back by that mean to get kW. Meter identity is not a feature, so the same three models serve every meter.

The split is by target time: train before 2014-01-01, validation on the first half of 2014 (early stopping and baseline choice only), test on the second half of 2014. The final models were refit on train plus validation, and the test window was scored once for this release.

The metric is MASE: for each series, the mean absolute forecast error divided by the mean error of the "same time yesterday" forecast over the training period. Below 1 means better than that simple forecast. For each horizon, the baseline is whichever of four (persistence, 1-day and 1-week seasonal naive, 1-day mean) had the lowest MASE on the **validation** window.

![The model is below the best simple baseline at every horizon, and every 95% CI of the difference lies below zero. The gap is widest at 1 hour.](/assets/images/tabular-gbdt-fraud-and-energy-load-fig-bars-energy-en.webp)
*Test MASE on the second half of 2014, mean over 332 series. Source: Thaki-EnergyLoad-Forecaster-v0.1 model card.*

| Horizon | Model MASE | Baseline MASE | ΔMASE 95% CI | Series where model is worse | Peak F1 (model / baseline) |
|---|---|---|---|---|---|
| 15 min | 0.517 | 0.675 (persistence) | [-0.176, -0.143] | 19 / 332 | 0.788 / 0.785 |
| 1 h | 0.628 | 1.003 (1-day seasonal naive) | [-0.395, -0.356] | 0 / 332 | 0.716 / 0.612 |
| 24 h | 0.784 | 1.003 (persistence) | [-0.236, -0.202] | 6 / 332 | 0.634 / 0.613 |

The confidence intervals come from a paired bootstrap over series with 10,000 resamples. The release rule was fixed before training: the upper bound of the ΔMASE CI below 0 on all three horizons, and peak F1 not worse than the baseline at 1 h and 24 h. Both held. The card does not read the +0.003 peak-F1 difference at 15 minutes as an improvement. At 24 hours, persistence and the 1-day seasonal naive give the same forecast because both use the same value.

The repository includes `reproduce_eval.py`. Run it on the UCI file you download and it reproduces every number in the card. In a fresh environment before release, the largest absolute difference was 1.7e-14.

## How to try them

For all three, download the repository and run `predict.py`. The anomaly models ship `make_example.py`, which writes random rows in the dataset layout so you can run the pipeline without the AI-Hub data. The rows are random, so the scores mean nothing.

```bash
pip install lightgbm pandas
python make_example.py --kind card --out example.csv
python predict.py --kind card --csv example.csv --out scores.csv   # random rows: scores are meaningless
```

When scoring real data, put each account's or card's earlier transactions in the same file as the rows to score. History features are built from rows in the same file. A single isolated row gets empty history.

The load model takes a CSV whose first column is the timestamp and whose other columns are kW per meter, on a gap-free 15-minute grid.

```bash
pip install lightgbm numpy pandas
python predict.py --csv load.csv --out forecast.csv
python reproduce_eval.py --data <path to the file you downloaded from UCI> --model-dir . --out eval.json
```

If the trailing 7-day window has a gap or a needed lag is missing, that forecast is NaN, because the model never saw such rows in training.

## Why ThakiCloud released tabular models

ThakiCloud's ai-platform has a tabular training path. It takes CSV or Parquet datasets and runs models such as XGBoost, LightGBM and CatBoost as platform training jobs. In structured-data tasks like transaction anomaly detection or load forecasting, the question that matters most is not model size but "can I trust this score?"

These three models are a public example of how we answer that question. We split by time. We check for future-information leakage in code. We set simple rules and simple forecasts as baselines first. When the score goes down as a result, we release the lower one. We intend to use the same procedure as the starting point when we do this work on customer data. We are not claiming that these three models were trained through the ai-platform tabular path. This post is about the evaluation method.

## What to know before using them

For the two anomaly models:

- Synthetic data only. No claim about real-world fraud detection.
- Labels appear rule-generated. High scores most likely reflect recovered generator rules.
- The 2024 numbers do not come from a sealed test.
- History features need the entity's earlier transactions.
- Not validated as a fraud detection system. Do not use them to block or score real customers.

For the load forecaster:

- One dataset, one period, one split. Nothing was measured on Korean grid data, other countries' grids or GPU data-center load.
- 332 of 370 series were evaluated. The exclusion rules were fixed before training, but one of them (no non-zero value after 2014-07-01) looks at test-period observations. It was not used for any model input or training step, only to choose which series to score.
- No DST correction. We found that the UCI description and the observed values do not fully match, so we do not guarantee that the clock-change days are handled correctly in general. Error on those days was not measured separately.
- Pre-registered settings were kept and no tuning was done. The 15-minute and 1-hour models nearly hit the 3,000-iteration cap (2,998 and 3,000). Only a 25% sample of training origins was used.
- Point forecasts only. No prediction intervals, and hourly origins only.
- The dataset is public and widely used, so the test window is not a sealed independent test either.

## Closing

We did not release these models because their scores were high. The two anomaly models were released with the lower scores they got after future information was removed, and the cards say even those scores may reflect recovered generator rules. The load forecaster beat simple baselines at all three horizons under a time split and a release rule fixed in advance, and anyone can reproduce its numbers with the bundled script.

If you doubt the validation score of your own tabular model, start with two checks. Append later rows and see whether the features of earlier rows change. And measure the score of a single one-column rule first.

## Data sources and licenses

- Training data for the two anomaly models: AI-Hub, "Synthetic financial transaction and user-pattern data for anomaly detection" (71925). AI-Hub does not permit redistribution of the dataset. Neither the model repositories nor this post contain dataset rows, derived rows or per-transaction predictions. Get the data from AI-Hub under its terms of use.
- Training data for the load forecaster: ElectricityLoadDiagrams20112014, Artur Trindade, UCI Machine Learning Repository, [doi:10.24432/C58C86](https://doi.org/10.24432/C58C86), CC BY 4.0. The dataset is not included in the repository.
- Weights and code of all three models: Apache-2.0. Third-party notices are in each repository's `NOTICE`.
