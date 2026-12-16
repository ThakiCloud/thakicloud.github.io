---
title: "A Korean emergency call classifier missed 1,057 high-urgency calls"
seo_title: "A Korean emergency call classifier missed 1,057 high-urgency calls | ThakiCloud"
seo_description: "In held-out Gwangju transcripts, the model assigned the lowest urgency to 12.9% of calls labeled high."
excerpt: "In held-out Gwangju transcripts, the model assigned the lowest urgency to 12.9% of calls labeled high."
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

Of the calls labeled high urgency in the Gwangju evaluation, 1,057 landed in the lowest category. That error is easy to overlook in an average across all three classes.

## What the classifier could read

Thaki-ER119-Triage-KO takes transcripts of conversations between a Korean 119 operator and a caller. Speech rate and intonation disappear unless the transcript records them. The model predicts three labels for each call.

| Task | Classes | Labels |
|---|---|---|
| Urgency (primary task) | 3 | High, medium, low |
| Incident type | 4 | Medical, rescue, other, fire |
| Incident subtype | 16 | Cardiac arrest, general fire, property damage, severe illness and others |

![Misclassification of calls labeled high urgency](/tech-blog/assets/images/thaki-er119-triage-ko-fig-err-en.webp)

## How performance changed across regions

We held Gwangju out of training. On that set, urgency macro F1, which gives each class equal weight, beat the TF-IDF baseline by about 0.02.

| Test set | Input | Classifier | TF-IDF | Keywords | Difference from TF-IDF [95% CI] |
|---|---|---|---|---|---|
| Gwangju | Full call | 0.5388 | 0.5151 | 0.3831 | +0.0237 [0.0174, 0.0301] |
| Gwangju | First 60 s | 0.5369 | 0.5126 | 0.3783 | +0.0243 [0.0177, 0.0307] |
| Gwangju | First 30 s | 0.5167 | 0.4732 | 0.3492 | +0.0434 [0.0369, 0.0500] |
| Seoul and Incheon | Full call | 0.5974 | 0.5537 | 0.4344 | +0.0437 [0.0347, 0.0528] |
| Seoul and Incheon | First 30 s | 0.5642 | 0.5111 | 0.3879 | +0.0531 [0.0442, 0.0628] |

For a follow-up comparison, keep the same calls and count both directions of error separately. An increase in low-to-high mistakes can accompany a decrease in high-to-low mistakes even when the average barely moves.

This release is for research on transcripts only. It has no role in dispatch decisions. The example below illustrates how the research interface limits the transcript by time.

```python
# pip install torch transformers safetensors huggingface_hub sentencepiece
from huggingface_hub import hf_hub_download
import importlib.util, sys

path = hf_hub_download("ThakiCloud/Thaki-ER119-Triage-KO", "er119_triage.py")
spec = importlib.util.spec_from_file_location("er119_triage", path)
mod = importlib.util.module_from_spec(spec)
sys.modules["er119_triage"] = mod
spec.loader.exec_module(mod)

m = mod.ER119Triage("ThakiCloud/Thaki-ER119-Triage-KO")  # Use BF16 autocast if a GPU is available
turns = [  # Speaker, start in ms, text. Operator = 0, caller = 1
    (0, 0, "..."),
    (1, 3000, "..."),
]
print(m.predict(turns))               # Full call
print(m.predict(turns, cutoff_s=30))  # Turns starting in the first 30 seconds
```

## Sources and further reading

- [Thaki-ER119-Triage-KO](https://huggingface.co/ThakiCloud/Thaki-ER119-Triage-KO)
