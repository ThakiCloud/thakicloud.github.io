---
title: "A research-only urgency classifier for Korean 119 call transcripts: Thaki-ER119-Triage-KO"
seo_title: "Thaki-ER119-Triage-KO: performance and limits of a research preview that classifies urgency and incident type in Korean 119 call transcripts"
seo_description: "We released a bge-m3 based classifier that reads Korean 119 emergency call transcripts and outputs probabilities for 3 urgency levels plus incident type and sub-type. On calls from a region held out of training it reaches urgency macro-F1 0.5388, +0.0237 over TF-IDF, but it must not be used for dispatch or call ordering."
excerpt: "We released a bge-m3 based classifier that reads Korean 119 emergency call transcripts and outputs probabilities for 3 urgency levels plus incident type and sub-type. On calls from a region held out of training it reaches urgency macro-F1 0.5388, +0.0237 over TF-IDF, but it must not be used for dispatch or call ordering."
date: 2026-12-13
tags:
  - emergency-call
  - triage
  - text-classification
  - bge-m3
  - korean
  - public-safety
  - out-of-distribution
  - research-preview
permalink: /en/research/thaki-er119-triage-ko/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thaki-er119-triage-ko/"
---

![Introducing Thaki-ER119-Triage-KO. All numbers come from the HF model card.](/assets/images/thaki-er119-triage-ko-fig-title-en.webp)
*Introducing Thaki-ER119-Triage-KO. All numbers come from the HF model card.*

This post is for developers and researchers who are weighing whether a text classifier has any place in 119 emergency call handling or other public-safety work. The short answer: **Thaki-ER119-Triage-KO reads only the call transcript and classifies urgency slightly better than a TF-IDF baseline, but on a region it never saw in training it gets the urgency level wrong in roughly one call out of two. It is a research preview and cannot be used to decide dispatch or to order calls.**

ThakiCloud published the model on Hugging Face on November 3, 2026. Given the transcribed turns of the dispatcher and the caller, it returns probabilities for 3 urgency levels (high, medium, low), 4 incident types and 16 sub-types. On 23,364 calls from the Gwangju fire headquarters, none of which were used in training, urgency macro-F1 is 0.5388. Below we cover what the model does, where and how often it is wrong, how the evaluation criteria were handled, and what the training data and licenses are. Every number comes from the HF model card.

Model: [ThakiCloud/Thaki-ER119-Triage-KO](https://huggingface.co/ThakiCloud/Thaki-ER119-Triage-KO)

## The scope of use comes first

Emergency triage is a field where a wrong answer can hurt people. So the scope of use comes before any performance numbers. The points below restate the model card's status note and its "What we do not claim" section.

- **The status is research preview.** It is not fit for automated urgency triage or dispatch decisions.
- **Do not use its output to decide dispatch, rank calls or delay handling.** Every decision is made by a trained dispatcher. The model does not replace clinical judgement or the dispatcher's judgement.
- No claim is made for regions outside Seoul and Incheon (training) and Gwangju (evaluation), for other agencies' call-taking procedures, or for transcripts produced by speech recognition (ASR).
- There is no independent external evidence that the evaluation criteria were fixed before the results were seen.
- No comparison with other published models was made. The only baselines are TF-IDF and a keyword rule, both built on the same split.

Within that scope, acceptable uses are a research baseline, offline analysis, or comparing methods for classifying Korean emergency call text. Showing it as an assistive signal on a live call-taking screen is also outside what the card has validated.

## One transcript in, three sets of probabilities out

The input is a single string: the turns of one call joined in start-time order. Each turn gets a speaker tag such as `[화자0] text`, where 0 is the dispatcher and 1 is the caller. The maximum length is 1,024 tokens; longer calls are truncated. You can also restrict the input to turns that start within the first 30 or 60 seconds of the call. That option exists to see how much can be known early in a call.

The architecture is simple. The whole encoder of the multilingual embedding model `BAAI/bge-m3` (an XLM-RoBERTa large architecture) is fine-tuned, and three linear heads sit on the CLS vector that summarises the input. Each head handles one task. The encoder has 567,754,752 parameters and the heads 23,575.

![The keyword rule and TF-IDF are the card's baselines. The model fully fine-tunes the bge-m3 encoder and puts three linear heads on the CLS vector.](/assets/images/thaki-er119-triage-ko-fig-arch-en.webp)
*The keyword rule and TF-IDF are the card's baselines. The model fully fine-tunes the bge-m3 encoder and puts three linear heads on the CLS vector.*

The labels of the three tasks are the source dataset's Korean labels, used as is.

| Task | Classes | Labels |
|---|---|---|
| Urgency (primary task) | 3 | high, medium, low |
| Incident type | 4 | medical, rescue, other, fire |
| Incident sub-type | 16 | cardiac arrest, general fire, property accident, illness (severe), etc. |

The card also lists the training setup. The loss is cross-entropy weighted 1.0 for urgency, 0.5 for type and 0.5 for sub-type. To soften class imbalance, class weights are the square root of inverse frequency. Half of each training batch was cut to the first 15~90 seconds of the call so that the model also gets used to short inputs. AdamW, learning rate 2e-5, batch 16, 2 epochs; training took about 23 minutes on 1 NVIDIA B200. Model selection used dev urgency macro-F1 (averaged over full call, 60 s and 30 s), and epoch 2 was selected.

## On held-out Gwangju it beats TF-IDF by 0.0237

The unit is one call and the metric is macro-F1. Macro-F1 is the plain average of per-class F1, so failing on a small class costs points directly. There are two test sets.

- **test_ood**: all calls from the Gwangju fire headquarters (23,364 calls). The region was not used in training; this is the primary evaluation.
- **test_id**: validation calls from the training regions, Seoul and Incheon (13,320 calls).

![+0.0237 over TF-IDF (95% CI 0.0174 to 0.0301). The gain is above zero; a gain of at least +0.02 is not statistically shown.](/assets/images/thaki-er119-triage-ko-fig-bars-en.webp)
*+0.0237 over TF-IDF (95% CI 0.0174 to 0.0301). The gain is above zero; a gain of at least +0.02 is not statistically shown.*

Urgency results by condition are below. Intervals are 95% paired bootstrap intervals over calls (B = 2,000).

| Test set | Condition | This model | TF-IDF | Keyword | Δ vs TF-IDF [95% CI] |
|---|---|---|---|---|---|
| Gwangju | full call | 0.5388 | 0.5151 | 0.3831 | +0.0237 [0.0174, 0.0301] |
| Gwangju | first 60 s | 0.5369 | 0.5126 | 0.3783 | +0.0243 [0.0177, 0.0307] |
| Gwangju | first 30 s | 0.5167 | 0.4732 | 0.3492 | +0.0434 [0.0369, 0.0500] |
| Seoul/Incheon | full call | 0.5974 | 0.5537 | 0.4344 | +0.0437 [0.0347, 0.0528] |
| Seoul/Incheon | first 30 s | 0.5642 | 0.5111 | 0.3879 | +0.0531 [0.0442, 0.0628] |

Three things to read from this. First, on Gwangju full calls the model is better than TF-IDF, because the lower end of the interval is above 0. The pre-set target of +0.02, however, is cleared only by the point estimate, not by the lower bound (0.0174). There is no basis for saying "at least +0.02 better". Second, the gap to TF-IDF is largest, +0.0434, when only the first 30 seconds are seen. One reading is that a context-aware encoder helps a little more when the input is short, but the absolute score there, 0.5167, is lower than on the full call. Third, the score drops from the training regions (0.5974) to Gwangju (0.5388). It could drop further elsewhere, and that has not been measured.

The auxiliary tasks are mixed. On Gwangju, incident type scores 0.6790 against 0.6742 for TF-IDF; the interval of the +0.0048 difference, [−0.0058, 0.0143], includes 0. No improvement in incident type on the held-out region can be claimed. Sub-type scores 0.4483 on Gwangju against 0.4151 for TF-IDF, and the difference was not tested.

## It predicts 12.9% of high-urgency calls as low

What matters more than the average is the direction of the errors. In emergency triage the dangerous error is calling an urgent call less urgent. Taking only the calls whose true label is high from the Gwangju full-call urgency confusion matrix gives this.

![1,057 high-urgency calls (12.9%) were predicted as low. That error rules out using the model to deprioritise calls.](/assets/images/thaki-er119-triage-ko-fig-err-en.webp)
*1,057 high-urgency calls (12.9%) were predicted as low. That error rules out using the model to deprioritise calls.*

Of 8,195 truly high-urgency calls, only 4,678 were predicted high; 2,460 were predicted medium and 1,057 low. The card states that these 1,057 calls alone rule out using the model to push calls back. Per-class urgency F1 is 0.6094 for high, 0.4881 for medium and 0.5189 for low. Medium calls slide to low especially often (3,961 calls).

Incident types also vary a lot by class. Gwangju type F1 is 0.9705 for medical (17,945 calls), 0.7702 for rescue (4,517 calls) and 0.7903 for fire (736 calls), but 0.1851 for other (166 calls). The weakest sub-types are accident 0.0181 (788 calls), other medical 0.0210 (163 calls) and illness (severe) 0.3844 (1,425 calls); the strongest are other rescue 0.8459 (1,549 calls), property accident 0.7251 (1,282 calls) and cardiac arrest 0.6738 (467 calls). Classes with fewer than 50 calls, such as wildfire (12 calls), pregnancy (42 calls) and suicide (40 calls), give unstable F1 that should not be trusted.

## All six gates passed, but their timing is not independently verified

Six pass/fail gates (G1~G6) were written down before training, and the outcome is 6/6 passed (GO).

| Gate | Condition | Result |
|---|---|---|
| G1 | Gwangju full urgency, Δ vs TF-IDF, CI lower bound > 0 | pass (0.0174) |
| G2 | same Δ, point estimate ≥ +0.02 | pass (+0.0237; CI lower bound below 0.02) |
| G3 | Gwangju first-30 s urgency, Δ vs TF-IDF, CI lower bound > 0 | pass (0.0369) |
| G4 | Seoul/Incheon full urgency, Δ vs TF-IDF, CI lower bound > −0.01 | pass (0.0347) |
| G5 | Gwangju full urgency, Δ vs keyword, CI lower bound > 0 | pass (0.1479) |
| G6 | Gwangju full incident type, Δ vs TF-IDF ≥ −0.01 | pass (+0.0048) |

There is one caveat. Internal records (file timestamps, commit order) are consistent with the gates being written first. But there is no externally timestamped evidence that the gates were fixed before the results were seen. The card therefore leaves the pre-registration status as **not independently verified (VERIFICATION_INSUFFICIENT)**. Gate outcomes and provenance are reported separately and never merged into a claim like "passed a pre-registered evaluation". This post follows the same rule.

Passing the gates (GO) also does not mean fitness for real use. All six gates ask "is it better than a baseline?". None asks whether the absolute performance is good enough for call handling. The two should not be read together.

Reproducibility was checked separately. When the published files were re-scored in the training environment, macro-F1 matched the training job within 0.002 on all six cells (split × condition), and argmax agreement was at least 99.5%. Reproducing the numbers from outside requires requesting the data from AI Hub directly.

## How to use it

The repository ships the encoder weights, the classification heads (`heads.safetensors`) and an inference module (`er119_triage.py`). A shortened version of the card's example:

```python
# pip install torch transformers safetensors huggingface_hub sentencepiece
from huggingface_hub import hf_hub_download
import importlib.util, sys

path = hf_hub_download("ThakiCloud/Thaki-ER119-Triage-KO", "er119_triage.py")
spec = importlib.util.spec_from_file_location("er119_triage", path)
mod = importlib.util.module_from_spec(spec)
sys.modules["er119_triage"] = mod
spec.loader.exec_module(mod)

m = mod.ER119Triage("ThakiCloud/Thaki-ER119-Triage-KO")  # bf16 autocast on GPU if available
turns = [  # (speaker, start_ms, text); speaker 0 = dispatcher, 1 = caller
    (0, 0, "..."),
    (1, 3000, "..."),
]
print(m.predict(turns))               # whole call
print(m.predict(turns, cutoff_s=30))  # only turns starting in the first 30 s
```

`predict` returns `label`, `prob` and `probs` for each of `urg` (urgency), `dl` (type) and `dm` (sub-type). If you already have joined strings, use `predict_proba(texts)`.

The repository's `examples_synthetic.json` holds three short calls invented by the authors. They do not come from the dataset, so there is no real caller, place or event in them. The figure below summarises each of the three calls in one line and adds the model's output. They only show the input format and are not evidence of accuracy. No call text from the dataset appears in this post.

![The three calls were invented by the authors and have nothing to do with the dataset. They show the input format and are not evidence of accuracy.](/assets/images/thaki-er119-triage-ko-fig-io-en.webp)
*The three calls were invented by the authors and have nothing to do with the dataset. They show the input format and are not evidence of accuracy.*

All three look as if the model got urgency and type right with very high confidence. That is because they are short, textbook-like invented calls. On real Gwangju calls, as the previous section showed, it gets urgency wrong roughly one time in two. A high probability is not a guarantee of a correct answer.

The model reads text only. Putting it on real calls would need speech recognition in front, and every number above was measured on the dataset's human transcripts, not on speech recognition output. Recognition errors could lower the scores further.

## Training data and licenses

- **Training data**: AI Hub: "위급상황 음성/음향(고도화) - 119 지능형 신고접수 음성 인식 데이터" (Emergency speech/sound (advanced): 119 intelligent call-taking speech recognition data, dataset 71768). It was built from calls to the Seoul, Incheon and Gwangju fire headquarters. Source: AI Hub (aihub.or.kr).
- **Splits**: train 101,192 calls, dev 5,198 calls (Seoul and Incheon), test_id 13,320 calls (Seoul and Incheon), test_ood 23,364 calls (all of Gwangju).
- **What is published**: the repository contains none of that data. No audio, no transcripts, no processed or derived records, no per-call predictions. Only weights, configuration, the inference module, aggregate metrics and invented examples are published. According to AI Hub's written guidance, models trained on this data may be published on the condition that the data is not redistributed and the source is credited. Whether a given use matches the dataset's purpose and terms is for the user to judge.
- **Licenses**: the model weights are CC BY 4.0. The base model `BAAI/bge-m3` is MIT licensed, and the tokenizer files are unchanged copies from bge-m3.
- **Privacy checks**: we checked that no text in the repository overlaps the training transcripts by 15 characters or more, and that no phone-number or resident-registration-number patterns appear. A model-inversion attack that tries to recover training data from the weights was not run. Because the model is a classifier with no generative output we consider the risk low, but we cannot say it is zero.

## Why ThakiCloud published this model

In fields like public safety, where data access is restricted, public baselines for "how far can Korean text alone go" are rare. This model is one honest measurement for that question. We published that it beats TF-IDF, that the gap is small and that it still calls urgent calls less urgent. Researchers working on the same data can use these numbers as a baseline to beat.

From the ThakiCloud ai-platform side, the low training cost stands out. As an encoder classifier it finished training in about 23 minutes on 1 GPU. With this model we followed, end to end, the procedure of training and evaluating restricted-access public data on domestic infrastructure and publishing only weights and aggregate metrics instead of data. That said, the model has not been deployed in any real call-taking system, and we do not recommend such a deployment.

## Limits to know before using it

- **Regional extrapolation**: trained on Seoul and Incheon, and the score fell on Gwangju. Other regions, dispatch centres and procedures were not measured.
- **Label definitions**: urgency labels follow the source dataset's annotation. How they map to any operational triage scale is unknown.
- **Text only**: tone of voice, background noise, silence and other audio cues are ignored. Speech recognition errors were not simulated.
- **Long calls**: truncated at 1,024 tokens.
- **Single training run**: trained once with seed 0. Variance across seeds was not measured.
- **Comparison scope**: no comparison with other published models. Every number was measured by us on the same splits.
- **Timing evidence for the gates**: not independently verified (VERIFICATION_INSUFFICIENT).

## Closing

Thaki-ER119-Triage-KO is a research preview that reads 119 call transcripts and outputs urgency and incident-type probabilities. On held-out Gwangju calls it reaches urgency macro-F1 0.5388, +0.0237 over TF-IDF, yet it predicts 12.9% of truly high-urgency calls as low. It must not be used for dispatch decisions, call ranking or delaying calls, and the decision always belongs to the dispatcher.

If you want to try it for research, start by checking the input format with the invented examples in the repository, then request the data from AI Hub yourself and reproduce the card's numbers. If you are looking for ways to beat this model, look first at how much the high-predicted-as-low error shrinks, before the average score.

Model card: [ThakiCloud/Thaki-ER119-Triage-KO](https://huggingface.co/ThakiCloud/Thaki-ER119-Triage-KO)
