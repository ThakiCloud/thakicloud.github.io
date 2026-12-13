---
title: "5-Step Generation v0.2 and a 4-Step Editor That Keeps the Source: Two ThakiImage Adapters"
seo_title: "ThakiImage-FewStep-v0.2 (Qwen Research License) and ThakiImage-Edit-FewStep-v0.1 (Apache-2.0): sealed evaluation results and limits"
seo_description: "The 5-step LoRA v0.2 for Qwen-Image-2.1 scores PickScore +0.188 over our earlier 5-step adapter on a 300-prompt sealed set (non-commercial research only). The editing LoRA for FLUX.2 [klein] 4B raises source similarity by +0.063 but follows edit instructions slightly less (Apache-2.0)."
excerpt: "The 5-step LoRA v0.2 for Qwen-Image-2.1 scores PickScore +0.188 over our earlier 5-step adapter on a 300-prompt sealed set (non-commercial research only). The editing LoRA for FLUX.2 [klein] 4B raises source similarity by +0.063 but follows edit instructions slightly less (Apache-2.0)."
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

Teams that put an image generation model into a product tend to hear two complaints. One is that a single image takes 40 steps and there is never enough GPU. The other is "I only asked to change the hat color, and the background and the shadows changed too." The two adapters ThakiCloud released on Hugging Face each target one of these complaints.

[ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2) is a LoRA that runs Qwen-Image-2.1 in 5 steps. On a 300-prompt sealed evaluation set used only once, its PickScore was +0.188 higher than our earlier 5-step adapter. [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1) is a LoRA that makes the FLUX.2 [klein] 4B editor touch less of the source image. Source similarity goes up, while how closely it follows the edit instruction goes down a little.

The licenses come first. **FewStep-v0.2 is non-commercial research and evaluation only, under the Qwen Research License**, and **Edit-FewStep-v0.1 is Apache-2.0**. This post copies the numbers and limitations from the two model cards as written, and links to the earlier post instead of repeating it.

## The two adapters cut different costs

Both carry the FewStep name, but they do different jobs. The generation adapter cuts the number of steps to save GPU time. The editing adapter keeps the step count and cuts the problem of changing parts that should stay the same.

![FewStep v0.2 distills a 40-step generator into 5 steps, and Edit v0.1 adds a LoRA to an editor that is already 4-step so it touches less of the source.](/assets/images/thakiimage-fewstep-v02-and-edit-fig-arch-en.webp)
*FewStep v0.2 distills a 40-step generator into 5 steps, and Edit v0.1 adds a LoRA to an editor that is already 4-step so it touches less of the source. Drawn from the training sections of both model cards.*

| Item | ThakiImage-FewStep-v0.2 | ThakiImage-Edit-FewStep-v0.1 |
|---|---|---|
| Task | Text-to-image generation | Image editing |
| Base model | Qwen/Qwen-Image-2.1 | black-forest-labs/FLUX.2-klein-4B |
| LoRA size | rank 64, BF16, 335.6MB (224 modules) | rank 16, BF16, 37.4MB (80 modules) |
| Steps | 5 steps, no CFG | 4 steps, guidance 1.0 |
| Evaluated resolution | 1024x1024 | 512x512 |
| License | Qwen Research License, non-commercial research and evaluation only | Apache-2.0 (the base model's license applies separately) |
| Status | Research Release | Research Preview |

The FewStep in the editing adapter's name does not mean it was distilled. The card says the official FLUX.2 [klein] 4B is already a 4-step model and the name refers to that 4-step setting.

## The 5-step v0.2 scores higher than the earlier 5-step adapter

v0.1 is the [Qwen-Image-2.1 FewStep adapter](/tech-blog/en/research/qwen-image-fewstep/) we released in September. That post explains what DMD2 distillation is and why cutting the 40 steps is the main cost. Here we only cover what changed in v0.2. DMD2 is a distillation method that matches distributions so that a few-step student imitates what the original model produces over many steps.

v0.2 inherits no weights from any earlier ThakiCloud adapter. It starts fresh from the original Qwen-Image-2.1, runs 1,200 updates of 5-step DMD2 with a global batch of 4 and one seed, and uses the final checkpoint as is. Training used only text prompts, no images.

The 33,305 training prompts were made without any external prompt dataset. They combine ThakiCloud's own category scheme, prompts written by a language model (Qwen3.8-27B, Apache-2.0) and our own text-rendering templates. We also checked overlap with the evaluation prompts. The training prompts contain 0 exact copies of evaluation prompts and 0 near-duplicates with word 3-gram Jaccard of 0.6 or more. There were also 0 cases where an evaluation answer text was quoted in a training prompt. The text-rendering questions do share templates and word pools with the training text prompts, so that part is not a fully out-of-distribution test.

The evaluation set has 300 prompts: 243 from PartiPrompts and 57 text-rendering prompts, used neither for training nor for choosing the candidate. The candidate checkpoint, the comparison arms and the release gate were fixed before the single run. Each prompt kept the same seed, and differences are paired comparisons with the earlier adapter (10,000 bootstrap resamples, 95% confidence interval).

![v0.2 is +0.188 above the earlier 5-step adapter and +0.277 above the 40-step base.](/assets/images/thakiimage-fewstep-v02-and-edit-fig-bars-en.webp)
*v0.2 is +0.188 (95% CI +0.095 to +0.281) above the earlier 5-step adapter and +0.277 above the 40-step base. The axis starts at 22.0, so the bar length gaps look larger than they are.*

| Arm | PickScore | CLIP-H | SigLIP 2 | Text exact (of 57) | Seed diversity (LPIPS) |
|---|---|---|---|---|---|
| Qwen-Image-2.1, 40 steps (reference) | 22.284 | 35.923 | 17.487 | 44 | 0.609 |
| Earlier 5-step adapter (v0.1) | 22.373 | 35.575 | 16.875 | 52 | 0.548 |
| **v0.2, 5 steps** | **22.561** | **36.367** | 17.243 | 51 | 0.575 |
| Delta vs. earlier adapter | +0.188 [+0.095, +0.281] | +0.792 [+0.260, +1.287] | +0.368 [+0.061, +0.663] | -1 (-1.75 pp) | +0.027 |
| Delta vs. 40 steps (not a gate) | +0.277 [+0.179, +0.371] | +0.444 [-0.095, +0.950] | -0.245 [-0.564, +0.081] | +7 | -0.034 |

Here is how to read the table. Against the earlier adapter, PickScore, CLIP-H and SigLIP 2 all have intervals above 0. Text rendering got 1 fewer prompt right out of 57. Against the 40-step base, PickScore is higher, but the CLIP-H and SigLIP 2 intervals include 0. The card writes this as "no difference detected", not "equal". On text rendering, v0.2 got 7 more prompts right than the 40-step base on this set.

The release gate had five rules fixed in advance: PickScore not worse than -0.05 (R1), the lower bound of CLIP or SigLIP 2 above 0 (R2), a text exact drop of at most 3 pp (R3), a seed-diversity drop of at most 0.02 (R4), and against the 40-step base, PickScore no more than 0.1 lower and CLIP no more than 0.3 lower (R5). All five passed. For R5 the reference was the 40-step arm of the same evaluation job, fixed before the results were opened.

Do not set this table next to the numbers in the earlier post. The September post used a 500-prompt set, and v0.2 was measured on a new 300-prompt sealed set. Because the sets differ, the absolute values are not comparable, and the only valid comparison with v0.1 is the table above, within this set. The 99% text rendering in the September post and the 51 of 57 here (52 for the earlier adapter) were measured on different prompt sets, and both overlap with the training templates in part.

## v0.2 needs its own scheduler to run correctly

v0.2 uses its own five sigmas, `[1.0, 0.94, 0.8571429, 0.6666667, 0.4]`. A sigma is the amount of noise left at each step, and the scheduler appends the final 0. That is why the bundled `inference.py` replaces the base scheduler and turns dynamic shift off.

```bash
pip install -r requirements.txt
python inference.py --adapter thakiimage_fewstep_5step_v0.2.safetensors \
  --prompt 'A neon shop sign that reads "OPEN LATE", rainy night' --out out.png
```

If you keep the base scheduler and pass the same sigmas, the values are shifted a second time. The card measured `[1.0, 0.92929, 0.824128, 0.542709, 0.02, 0.0]`, which is the wrong schedule for this adapter. Making sure the scheduler is replaced is the first thing to check when you use it.

We also checked the deployment path. The adapter attaches to the stock Diffusers `QwenImage21Pipeline` through `load_lora_weights` with no key conversion, and all 224 LoRA modules attach. Calling `disable_lora()` restores the no-adapter output exactly (pixel difference 0.0). With the same prompt and seed as the evaluation run, though, the images were not pixel-identical. The mean absolute difference per image had a median of 3.2 and a maximum of 9.3 (of 255), and the cause was not isolated. Re-scoring the same 300 prompts through this path gave differences too small to detect (PickScore +0.016 [-0.006, +0.038]), and text exact match was identical on all 57.

Speed was measured at batch 1, 1024x1024, 5 steps and BF16, with the model already on the GPU. On one NVIDIA B200 an image took 0.622 s, or 0.552 s with the LoRA fused, at a peak VRAM of 39.9GB. The evaluation ran on a separate NVIDIA H200, where in the same job the 40-step base took 6.24 s and v0.2 took 1.01 s, about 6.2x faster. The B200 and H200 numbers come from different machines, so we do not compare them directly.

Example images are in the model card's [grid A](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_a.jpg) and [grid B](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_b.jpg). They come from 12 fixed prompts at seed 0, with nothing hand-picked. Because this adapter is under a non-commercial research license, we link to them instead of copying generated images into this post. According to the card, English, Korean and Chinese text ("OPEN LATE", "FRESH BREAD", "안녕하세요", "欢迎光临") rendered correctly in these examples. On the other hand, "flat vector illustration" came out as a painterly illustration, and "dewdrop on a spider web" showed a single beaded strand instead of a web. Style words in prompts are not always honoured.

## The editing adapter keeps more of the source and follows instructions a little less

Edit-FewStep-v0.1 adds 80 rank 16 LoRA modules to the official FLUX.2 [klein] 4B and trains them for 300 updates. There are two training goals. First, stay close to the official model's own edit behaviour. This is called a self-distillation anchor: there is no separate teacher, and the official model's own prediction is the target. Second, protect the parts the edit should not reach. Each edit type gets its own preservation loss, so local edits keep the area outside the subject, background edits keep the subject, and style edits keep the structure. Inference cost is the same as the official model, 4 steps, with no extra network.

```python
import torch
from diffusers import DiffusionPipeline
pipe = DiffusionPipeline.from_pretrained("black-forest-labs/FLUX.2-klein-4B", torch_dtype=torch.bfloat16).to("cuda")
pipe.load_lora_weights("ThakiCloud/ThakiImage-Edit-FewStep-v0.1", weight_name="ThakiImage-Edit-FewStep-v0.1.safetensors")
out = pipe(image=src.resize((512, 512)), prompt="...", height=512, width=512,
           num_inference_steps=4, guidance_scale=1.0).images[0]
```

It also attaches to the stock Diffusers pipeline with all 80 LoRA modules and no key conversion. Re-scoring the same 300 rows through that path gave a source similarity of +0.0638 and an edit direction of -0.0137, within 0.0009 of the evaluation run on average, with the same verdicts. The evaluated setting is 512x512, 4 steps, guidance 1.0 and the pipeline's native scheduler. The card says not to pass your own `sigmas`, because the scheduler shifts them again. Use the official 4-step repo `FLUX.2-klein-4B`, not the `-base-` variant.

The evaluation set is 60 scenes times 5 edit attributes (object, material, color, background, style), 300 rows. The sources are synthetic images generated by FLUX.2 [klein] base 4B from templated prompts, and the instructions come from templates not used in training. 10 rows were removed before scoring: rows where a separate 50-step base reference edit did not move toward the instruction at all or changed under 1% of the image. The rule does not look at the official model's or the adapter's output. On the remaining 290 rows we measured "adapter result - official result" with the same inputs and the same noise.

| Metric (adapter - official) | Mean | 95% CI (row bootstrap) |
|---|---|---|
| Source similarity, DINOv2 (higher = closer to source) | +0.0629 | [+0.0551, +0.0711] |
| LPIPS outside the changed region (lower = closer to source, 157 rows) | -0.0053 | [-0.0071, -0.0035] |
| Edit direction match, SigLIP 2 (higher = follows instruction) | -0.0133 | [-0.0229, -0.0039] |
| Edit margin, SigLIP 2 | -0.0123 | [-0.0145, -0.0101] |

The source is clearly better preserved. The edit-direction score is slightly lower than the official model, and its interval excludes 0. It stayed inside the pre-set tolerance (mean at least -0.02085, lower bound above -0.0417), so the edit was judged "still effective", which does not mean "equal". The card says part of the higher source similarity likely comes from **editing less**, not only from better localisation, and this data cannot separate the two.

![Keeping the original (65%) and fewer artifacts (67%) favour the adapter; following the instruction (41%) favours the official model.](/assets/images/thakiimage-fewstep-v02-and-edit-fig-bars-judge-en.webp)
*Share of 60 pairs where Qwen3-VL-8B picked the adapter. 50% is a tie, and this is an automatic judge, not people. If the answer flipped when left and right were swapped, the pair counted as a tie.*

The automatic judge points the same way. Keeping the original (65%) and fewer artifacts (67%) went to the adapter more often, while following the edit instruction went to the official model more often, at 41% for the adapter. A separate yes/no instruction-following probe was also -0.071 lower for the adapter (CI [-0.107, -0.038]).

## Style and color edits get weaker

Splitting by edit type shows where the weaknesses sit.

| Group | Rows | Source sim. (DINOv2) | Edit direction | Edit still effective? |
|---|---|---|---|---|
| Local (object, material, color) | 170 | +0.048 | -0.0059 [-0.0184, +0.0060] | yes |
| Background | 60 | +0.056 | +0.0113 [-0.0080, +0.0272] | yes |
| **Global style** | 60 | +0.111 | **-0.0590 [-0.0818, -0.0376]** | no |
| Object | 53 | +0.064 | +0.0004 [-0.0096, +0.0096] | yes |
| Material | 58 | +0.055 | -0.0007 [-0.0162, +0.0147] | yes |
| **Color** | 59 | +0.028 | **-0.0167 [-0.0488, +0.0123]** | no (lower bound -0.0488 < -0.0417) |

The card's 20 examples are the first 4 scenes × 5 attributes, picked by a fixed rule, and they include the weak cases. The two images below are from the first scene. Each shows, from left to right, the source, the official model and this adapter. The adapter, the base model and FLUX.2 [klein] base 4B, which made the source images, are all Apache-2.0, so we reproduce them here.

![Object swap example. From left: source, official model, adapter. Both models replace the coat hanger with a similar wind chime.](/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-object.webp)
*Object swap ("Have a wind chime take the place of the coat hanger; leave the rest alone."). Both models replace it with a similar wind chime and keep the wooden deck and shadows. The card says the adapter shows no visible advantage in this example.*

![Style edit example. From left: source, official model, adapter. The official model turns the ring bright red; the adapter barely changes it.](/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-style.webp)
*Style edit ("Make this look like a 3D render while keeping the layout."). The official model shifts the dark maroon ring to a clearly red one, and the adapter barely changes it. This is the style weakness from the table above.*

Color edits behave the same way. In the card's second scene, the official model turns the green hook gray, while the adapter stops at a muted gray-green. The card's advice is to use the official model if you need the strongest possible edit.

The editing adapter's speed was measured on one NVIDIA B200 at batch 1, 4 steps and BF16. At 512x512 the official model took 0.250 s, the unfused LoRA 0.206 s and the fused LoRA 0.250 s; these differences are within run-to-run noise, so do not read them as "faster than official". At 1024x1024 the numbers were 0.630 s, 0.701 s and 0.645 s, so the unfused adapter adds about 11% and fusing removes most of it. Peak VRAM was 19.2GB at 512 and 21.1GB at 1024. Fusing the LoRA in BF16 and then calling `unfuse_lora()` did not return the exact official output, so if you need the official output, use `disable_lora()` or reload the pipeline.

## ComfyUI works, but it does not give the same picture

Both cards ship ComfyUI workflow files (graph and API format). Put the adapter in `models/loras/` and use the public split files from `Comfy-Org` for the base model. The v0.2 workflow sets the adapter's own 5-step sigma list and runs without CFG, so do not add a model-sampling shift node on top of it.

What was checked is narrow. In one run on a B200 on 2026-12-13, v0.2 had all 224 LoRA modules applied in ComfyUI over 24 prompt and seed pairs, and the sampler sigmas matched the reference list to within 1e-7. The same prompts and seeds in ComfyUI and in Diffusers were not pixel-identical (PSNR median 23.5 dB, minimum 12.7 dB). Mean PickScore was 23.89 against 23.90 and the seed-to-seed standard deviation is 0.53, so the two paths score alike, but you should not expect identical images. For the editing adapter, 20 rows at 512x512 had all 80 modules applied, with PSNR median 44.4 dB, minimum 21.4 dB, and mean PickScore 21.53 against 21.51.

Not checked: consumer GPUs, other ComfyUI versions, 8-step use of v0.2, and sizes other than 512x512 for the editing adapter.

## Five things to know before using them

**1. Both models come from one training seed and one evaluation run.** v0.2 was picked as the best of several candidates on a development set by a rule fixed beforehand. Development scores are optimistic, and the sealed result is a single run. A different seed may give different numbers.

**2. No human evaluation has been done.** The metrics are PickScore, CLIP-H, SigLIP 2, OCR exact match, LPIPS, DINOv2 and the Qwen3-VL-8B automatic judge only. Aesthetic preference and prompt faithfulness were not rated by people.

**3. The tested scope is narrow.** v0.2 was measured at 1024x1024 only, and English prompts dominate the evaluation. Korean and Chinese text rendering were only a small part of the 57 text prompts. Per-category results, HPSv2.1 and a separate text-rendering benchmark were not analysed. The editing adapter was evaluated only at 512x512, and 1024x1024 was only checked to run (the scheduler uses a different sigma grid at that resolution). The evaluation scenes are synthetic, template-written images only, so real photographs, people and text-in-image edits were not tested.

**4. Some editing analyses were added after seeing results.** The scene-level bootstrap, the Holm correction used for per-attribute statements, the left/right-swap rule in the automatic judge and the handling rule for a failed region-mask gate were added after the results were seen. They did not change the verdict, but do not treat them as pre-registered. The card also records that the confirmation set text was sealed after an earlier internal gate job had already been submitted, a deviation from the written order of steps.

**5. No safety training was added.** Both adapters inherit the base models' limitations and safety behaviour. The FLUX.2 [klein] 4B repository ships NSFW and protected-content filters and a watermarking example, and recommends that deployers use them.

## Licenses: FewStep v0.2 is non-commercial research, Edit v0.1 is Apache-2.0

The licenses differ, so where each can be used differs too.

**ThakiImage-FewStep-v0.2** is a derivative of Qwen/Qwen-Image-2.1 and is distributed under the **Qwen RESEARCH LICENSE AGREEMENT**. The repository's `LICENSE` is identical to the base model's license file. It is for **non-commercial research and evaluation only**, and commercial use requires a separate license from the Qwen licensor. As the license requires, it carries "Improved using Qwen", and the attribution and modification notice are in `NOTICE`. The name of this work does not use "Qwen" as its primary name, and it is not affiliated with or endorsed by the Qwen licensor.

**ThakiImage-Edit-FewStep-v0.1** is **Apache-2.0**. Running it requires the base model `black-forest-labs/FLUX.2-klein-4B` (Apache-2.0), which this repository does not redistribute. Use of the base model remains governed by its own license and the policies it references, and this adapter adds no restrictions and does not change them. The training instructions are ThakiCloud's own deterministic templates, and the source images were made with FLUX.2 [klein] base 4B. No third-party photographs, scraped data, or licensed datasets were used. It is not affiliated with or endorsed by Black Forest Labs.

The September [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1) (8-step and 5-step) is under the same Qwen Research License, so it is also non-commercial research and evaluation only. These adapters were evaluated for text-to-image only; editing with reference images was not verified.

Both cards state that the adapters are not intended for generating deceptive, unlawful or non-consensual content.

## How this fits a serving platform

ThakiCloud's Metis serves models on customer GPUs on top of Kubernetes. In that setting the advantage of a LoRA adapter is that one base model stays loaded and only a file of tens to hundreds of MB is swapped. We confirmed that both adapters attach to the stock Diffusers pipeline with no key conversion, so they can go onto an existing serving path without a separate runtime.

The license decides the use first. FewStep-v0.2 was about 6.2x faster than the 40-step base in the same H200 job, but it is non-commercial research and evaluation only, so it cannot go straight into a customer service. Its place is internal, non-commercial research, to try out a few-step distillation recipe. Edit-FewStep-v0.1 is Apache-2.0 and costs the same to run as the official model, so within the base model's license it can be an option for an editing path where "keep as much of the source as possible" matters. Jobs heavy on local edits, such as changing only the object, material or background in a product photo, match what this adapter was measured on. Keep in mind that it was not evaluated on real photographs. For jobs heavy on style or color edits, the official model is the better choice.

## Closing

FewStep-v0.2 is a 5-step adapter distilled fresh from the original Qwen-Image-2.1. On the sealed set it is higher than the earlier 5-step adapter on PickScore, CLIP-H and SigLIP 2, and 1 prompt lower out of 57 on text rendering. Its license is non-commercial research and evaluation only. Edit-FewStep-v0.1 is an Apache-2.0 adapter that makes the FLUX.2 [klein] 4B editor keep more of the source; the price is slightly weaker instruction following and weak style and color edits.

The first experiment is easy. For v0.2, run a few prompts that contain text through the bundled `inference.py` with the scheduler replaced. For the editing adapter, feed the same 512x512 inputs to the official model and the adapter and compare how much of the area that should not change survives. The card lists a planned editing adapter v0.2 aimed at style and color edits and instruction following.

- Model: [ThakiCloud/ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2) (Qwen Research License, non-commercial)
- Model: [ThakiCloud/ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1) (Apache-2.0)
- Earlier post: [Qwen-Image-2.1 in 5 Steps: One LoRA, One Fifth the Cost](/tech-blog/en/research/qwen-image-fewstep/)
