---
title: "Choosing a ThakiImage adapter for generation or editing"
seo_title: "Choosing a ThakiImage adapter for generation or editing | ThakiCloud"
seo_description: "The five-step generator improved on its predecessor. The editor kept more of the source image, sometimes at the expense of the requested change."
excerpt: "The five-step generator improved on its predecessor. The editor kept more of the source image, sometimes at the expense of the requested change."
date: 2026-12-13
tags:
  - text-to-image
  - image-editing
  - lora
  - diffusion-distillation
  - dmd2
  - qwen-image
  - flux2-klein
  - research-preview
  - hugging-face
permalink: /en/research/thakiimage-fewstep-v02-and-edit/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiimage-fewstep-v02-and-edit/"
---

If you ask for a blue hat in a portrait, you probably want the face and background left alone. An editor can also preserve too much. Leaving a red hat almost red earns high marks for similarity.

| Item | ThakiImage-FewStep-v0.2 | ThakiImage-Edit-FewStep-v0.1 |
|---|---|---|
| Task | Text to image | Image editing |
| Base model | Qwen/Qwen-Image-2.1 | black-forest-labs/FLUX.2-klein-4B |
| LoRA size | Rank 64, BF16, 335.6 MB (224 modules) | Rank 16, BF16, 37.4 MB (80 modules) |
| Steps | 5 steps, no CFG | 4 steps, guidance 1.0 |
| Evaluation resolution | 1024x1024 | 512x512 |
| License | Qwen Research License, noncommercial research and evaluation only | Apache-2.0 (base license applies separately) |
| Status | Research Release | Research Preview |

## Generating from a blank canvas

We used the same 300 held-out prompts for both five-step adapters. PickScore, a proxy for image preference, rose by about 0.19 on average with v0.2. The 40-step run provides a separate reference for what a longer schedule can produce.

| Configuration | PickScore | CLIP-H | SigLIP 2 | Exact text matches (out of 57) | Diversity across seeds (LPIPS) |
|---|---|---|---|---|---|
| Qwen-Image-2.1 at 40 steps (reference) | 22.284 | 35.923 | 17.487 | 44 | 0.609 |
| Previous 5-step adapter (v0.1) | 22.373 | 35.575 | 16.875 | 52 | 0.548 |
| **v0.2 at 5 steps** | **22.561** | **36.367** | 17.243 | 51 | 0.575 |
| Change from v0.1 | +0.188 [+0.095, +0.281] | +0.792 [+0.260, +1.287] | +0.368 [+0.061, +0.663] | -1 (-1.75 pp) | +0.027 |
| Change from 40 steps (reference only) | +0.277 [+0.179, +0.371] | +0.444 [-0.095, +0.950] | -0.245 [-0.564, +0.081] | +7 | -0.034 |

![Preference scores across generation methods](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-fig-bars-en.webp)

For a poster, look closely at the 57 prompts with text. An attractive design can still misspell the headline.

## Check the hat and the background separately

On FLUX.2 [klein] 4B, the editing adapter improved source similarity while losing ground on instruction alignment. Compare the base model on the same image for a drastic change in color or style. For a local repair, zoom in just outside the edited region.

| Metric (adapter minus official pipeline) | Mean | 95% CI (row bootstrap) |
|---|---|---|
| Source similarity, DINOv2 (higher is closer) | +0.0629 | [+0.0551, +0.0711] |
| LPIPS outside edited area (lower is closer, 157 rows) | -0.0053 | [-0.0071, -0.0035] |
| Edit alignment, SigLIP 2 (higher is better) | -0.0133 | [-0.0229, -0.0039] |
| Edit margin, SigLIP 2 | -0.0123 | [-0.0145, -0.0101] |

![Object replacement before and after editing](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-object.webp)

![How source preservation affects a style change](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-style.webp)

## Loading the generator

Use the release’s five-step schedule. Version 0.2 specifies the noise level at each step, so a scheduler that transforms those values again will change the sampling sequence. The Qwen generator is licensed for noncommercial research and evaluation. Check the base model terms separately for the editing adapter.

```bash
pip install -r requirements.txt
python inference.py --adapter thakiimage_fewstep_5step_v0.2.safetensors \
  --prompt 'A neon shop sign that reads "OPEN LATE", rainy night' --out out.png
```

```python
import torch
from diffusers import DiffusionPipeline
pipe = DiffusionPipeline.from_pretrained("black-forest-labs/FLUX.2-klein-4B", torch_dtype=torch.bfloat16).to("cuda")
pipe.load_lora_weights("ThakiCloud/ThakiImage-Edit-FewStep-v0.1", weight_name="ThakiImage-Edit-FewStep-v0.1.safetensors")
out = pipe(image=src.resize((512, 512)), prompt="...", height=512, width=512,
           num_inference_steps=4, guidance_scale=1.0).images[0]
```

## Sources and further reading

- [ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2)
- [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1)
- [Few-step generation with Qwen-Image](/tech-blog/en/research/qwen-image-fewstep/)
- [examples_grid_a.jpg](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_a.jpg)
- [examples_grid_b.jpg](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_b.jpg)
- [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1)
