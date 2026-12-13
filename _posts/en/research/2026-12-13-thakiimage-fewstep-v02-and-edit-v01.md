---
title: "Three ThakiImage Adapters: Better 5-Step Generation, and Editing That Keeps More by Changing Less"
seo_title: "ThakiImage-FewStep-v0.2 and ThakiImage-Edit-FewStep-v0.1: sealed-set results and limitations"
seo_description: "ThakiImage-FewStep-v0.2, a 5-step LoRA for Qwen-Image-2.1, scored 0.188 PickScore above our earlier 5-step adapter on 300 sealed prompts. ThakiImage-Edit-FewStep-v0.1, an editing LoRA for FLUX.2 [klein] 4B, keeps the source image closer but follows edit instructions slightly less than the official model. Licenses, evaluation conditions and limitations in one place."
excerpt: "For teams that want fewer diffusion steps, or edits that change one part of a photo and leave the rest alone. The 5-step generation adapter v0.2 scored higher than its predecessor on a sealed set, and the editing adapter v0.1 keeps more of the source at the cost of following instructions a little less."
date: 2026-12-13
tags:
  - ThakiImage
  - Qwen-Image
  - FLUX.2
  - LoRA
  - Diffusion Distillation
  - Image Editing
  - Hugging Face
  - research-preview
permalink: /en/research/thakiimage-fewstep-v02-and-edit-v01/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiimage-fewstep-v02-and-edit-v01/"
---

Teams that run image generation in production usually worry about two things: the GPU time each image costs, and edits that were meant to touch one part of a photo but end up changing the rest. ThakiCloud has released two new LoRA adapters on Hugging Face aimed at those two problems. [ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2), which runs Qwen-Image-2.1 in 5 steps, scored 0.188 PickScore above our earlier 5-step adapter on a 300-prompt sealed evaluation set that was opened only once. [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1), an editing adapter for FLUX.2 [klein] 4B, keeps the source image closer, but follows edit instructions slightly less than the official model.

We covered the training method and speed of [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1), released in September, in an [earlier post](/tech-blog/en/research/qwen-image-fewstep/). This post covers what the two newer adapters change, and what the sealed evaluations did and did not show.

![Title card for the three ThakiImage adapters](/assets/images/thakiimage-fewstep-v02-and-edit-v01-fig-title-en.webp)
*The three released adapters and the headline sealed-set number for v0.2.*

## The three adapters differ in purpose and license

The names are similar, but the base models and licenses are not. Check the last two columns first if you are thinking about commercial use.

| Adapter | Base model | Task | Steps | Resolution evaluated | License |
|---|---|---|---|---|---|
| Qwen-Image-2.1-FewStep-v0.1 | Qwen-Image-2.1 | Text-to-image | 8, 5 | 1024x1024 | Qwen Research License (non-commercial) |
| ThakiImage-FewStep-v0.2 | Qwen-Image-2.1 | Text-to-image | 5 | 1024x1024 | Qwen Research License (non-commercial) |
| ThakiImage-Edit-FewStep-v0.1 | FLUX.2 [klein] 4B | Image editing | 4 | 512x512 | Apache-2.0 |

v0.1 and v0.2 inherit the base model's Qwen Research License, so they are for research and evaluation only. Commercial use needs a separate license from the Qwen licensor. The editing adapter is released under Apache-2.0, and its base model FLUX.2 [klein] 4B is Apache-2.0 as well. Use of the base model is still governed by that model's own license and policies.

## v0.2 was retrained from the original base model

v0.2 is a rank-64, BF16, 335.6 MB LoRA. It does not inherit any weights from the earlier adapter: 5-step DMD2 distillation was started fresh from the original Qwen-Image-2.1. DMD2 is a distillation method that trains a few-step student to match the image distribution the original model produces over many steps. Training used text prompts only, no images, and the release is the final checkpoint of a single run with 1,200 updates, global batch 4 and one seed.

The 33,305 training prompts come from ThakiCloud's own category scheme, prompts written by a language model (Qwen3.8-27B, Apache-2.0) and our own text-rendering templates. No external prompt datasets were used. Checking the sealed evaluation prompts against the training prompts found 0 exact and 0 near-duplicates (word 3-gram Jaccard 0.6 or higher). The text-rendering questions do share templates and word pools with the training text prompts, so text-rendering results are not a fully out-of-distribution test.

## On 300 sealed prompts it scored above the earlier 5-step adapter

The evaluation set has 300 prompts: 243 from PartiPrompts and 57 text-rendering prompts. It was not used for training or for choosing the candidate, and it was opened once. The candidate (fixed by checksum), the comparison arms and the release rules were all fixed before the results were seen. The control is our earlier public 5-step adapter (v0.1 5-step).

![Sealed-set PickScore comparison](/assets/images/thakiimage-fewstep-v02-and-edit-v01-fig-bars-en.webp)
*PickScore on the 300 sealed prompts: 40-step base 22.284, earlier 5-step adapter 22.373, v0.2 at 5 steps 22.561. The axis starts at 22.0.*

PickScore is a scoring model trained to mimic human preference, while CLIP-H and SigLIP 2 measure how well the image matches the prompt. Paired against the earlier 5-step adapter, v0.2 was higher on PickScore by +0.188 (95% CI +0.095 to +0.281), on CLIP-H by +0.792 (+0.260 to +1.287) and on SigLIP 2 by +0.368 (+0.061 to +0.663). All three intervals sit above zero. Seed diversity (LPIPS), which measures how much the output changes with the seed, rose from 0.548 to 0.575. On the other side, exact text rendering was 51 of 57 prompts, one fewer than the earlier adapter's 52.

Against the 40-step base, PickScore was higher by +0.277 (+0.179 to +0.371). The CLIP-H and SigLIP 2 intervals include zero, which means no difference was detected, not that the two are equal. Text rendering on this set was 7 prompts better than the 40-step base (44). All five release rules fixed in advance were passed.

The 99% text-rendering figure in the v0.1 post and the 52/57 here were measured on different prompt sets, so they cannot be compared directly. Both sets also overlap with the training templates to some degree.

## Five steps ran about 6.2x faster than 40 on the same GPU

In the NVIDIA H200 evaluation job, one 1024x1024 image took 6.24 s with the 40-step base and 1.01 s with v0.2. That ratio, measured inside the same job, is about 6.2x. Separately, on an NVIDIA B200, v0.2 took 0.622 s unfused and 0.552 s with the LoRA fused, with 39.9 GB peak VRAM. The B200 and H200 numbers come from different machines and are not compared with each other.

<figure class="fig-video"><video src="/assets/images/thakiimage-fewstep-v02-and-edit-v01-fig-race-en.mp4" poster="/assets/images/thakiimage-fewstep-v02-and-edit-v01-fig-race-en.webp" autoplay muted loop playsinline preload="metadata" aria-label="In the same H200 evaluation job the 40-step base took 6.24 s per image and v0.2 at 5 steps took 1.01 s (about 6.2x). The number on the right is how many images finish in 8 seconds."></video><figcaption>In the same H200 evaluation job the 40-step base took 6.24 s per image and v0.2 at 5 steps took 1.01 s (about 6.2x). The number on the right is how many images finish in 8 seconds.</figcaption></figure>

One thing matters when you deploy it. v0.2 was trained on its own sigma list, so the scheduler has to be replaced the way the bundled `inference.py` does it. If you keep the base scheduler and pass the same list, the sigmas are shifted a second time and end up as `[1.0, 0.92929, 0.824128, 0.542709, 0.02, 0.0]`. Re-scoring the same 300 prompts through the stock Diffusers pipeline found no difference from the evaluation run (PickScore +0.016, CI -0.006 to +0.038), but the images were not pixel-identical.

## The editing adapter keeps more of the source and follows instructions a little less

The editing adapter is a small LoRA: rank 16, 37.4 MB. The official FLUX.2 [klein] 4B is already a 4-step editor, so this adapter is not a step-reducing distillation; "FewStep" in the name refers to that 4-step setting. LoRA was added to 80 modules and trained for 300 updates to stay close to the official model's edit behaviour while leaving the areas an edit should not reach as they were.

Local edits keep the area outside the subject, background edits keep the subject, and style edits keep the structure. Inference cost is the same as the official model: 4 steps, no extra network.

![Structure comparison of the official FLUX.2 klein 4B editor and the preservation adapter](/assets/images/thakiimage-fewstep-v02-and-edit-v01-fig-arch-en.webp)
*Both paths run 4 steps at guidance 1.0. The adapter uses the official model's own edit behaviour as its anchor and is trained to leave the areas an edit should not touch as they were.*

The evaluation used 60 scenes times five edit attributes (object, material, color, background, style), 300 rows, of which 10 were excluded by a rule fixed in advance, leaving 290. Each comparison is the adapter result minus the official result on the same input with the same noise.

Source similarity (DINOv2) rose by +0.0629 (+0.0551 to +0.0711), and LPIPS outside the changed region fell by -0.0053, meaning closer to the source. Edit direction (SigLIP 2), which measures how far the image moved toward the instruction, was -0.0133 (-0.0229 to -0.0039), an interval that excludes zero. It stayed inside the tolerance set in advance, so the edit was judged "still effective", which is not the same as "equal to the official model".

Splitting by edit type shows where the weakness sits.

| Group | Rows | Source similarity delta | Edit direction delta (95% CI) | Edit still effective? |
|---|---|---|---|---|
| Local edits (object, material, color) | 170 | +0.048 | -0.0059 (-0.0184 to +0.0060) | Yes |
| Background | 60 | +0.056 | +0.0113 (-0.0080 to +0.0272) | Yes |
| Global style | 60 | +0.111 | -0.0590 (-0.0818 to -0.0376) | No |
| Color (one attribute within local edits) | 59 | +0.028 | -0.0167 (-0.0488 to +0.0123) | No (lower bound -0.0488) |

Global style edits show the largest rise in source similarity together with the largest drop in edit direction. The model card also notes that part of the higher source similarity is likely a weaker edit, and that the current data cannot separate better localisation from editing less. When an automatic judge (Qwen3-VL-8B) compared 60 pairs, it picked the adapter 65% of the time for keeping the original and 67% for fewer artifacts, but only 41% for following the instruction. No human evaluation has been done.

![Background edit example: source, official model, adapter](/assets/images/thakiimage-fewstep-v02-and-edit-v01-ex-background.webp)
*From left: source, official model, adapter. The instruction is "Change what is behind the coat hanger to a night sky full of stars." Model card examples were picked by a fixed rule, not by hand.*

![Style edit example: source, official model, adapter](/assets/images/thakiimage-fewstep-v02-and-edit-v01-ex-style.webp)
*Style is a weak case. The official model shifts the dark maroon ring to a clearly red one; the adapter barely changes it.*

If you need the strongest possible edit, use the official model. This adapter is aimed at cases like changing only the background of a product photo, or swapping one object while keeping everything else.

## Limitations to know before using them

All three adapters were evaluated with automatic metrics only; there was no human evaluation. v0.2 and the editing adapter were each trained with one seed, and each candidate was chosen on a development set by a rule fixed beforehand. A different seed may give different numbers.

v0.2 was evaluated at 1024x1024 only, and English prompts dominate the evaluation. Korean and Chinese text rendering were only a small part of the 57 text prompts. In the card examples the adapter did not always honour style words in prompts: "flat vector illustration" came out as a painterly illustration.

The editing adapter was evaluated at 512x512 only. 1024x1024 was smoke-tested but image quality there was not evaluated, and at that resolution the scheduler uses a different sigma grid from training. The evaluation scenes are all synthetic images generated by FLUX.2 [klein] base 4B from templated prompts, so real photographs, people and text-in-image edits were not tested.

The scene-level bootstrap, the Holm correction and the left/right-swap rule were added after seeing results and should not be read as pre-registered. The card also records a procedural deviation: the confirmation set's text was sealed after an earlier internal gate job had already been submitted. After fusing and unfusing the LoRA in BF16, the official output did not come back bit-exact, so use `disable_lora()` or reload the pipeline.

All three adapters inherit the base models' limitations and safety behaviour; no safety training was added.

## Through the lens of Metis and Paxis

When image generation runs as a service, GPU time per image depends heavily on the step count. Step-reducing adapters are an experiment in running image generation workloads on Metis with less GPU time. From a work-automation angle, the editing adapter's direction is more direct. If an agent such as Paxis takes on the job of fixing product images, whether it changes only what was asked and preserves the rest decides whether the result can be used as is. All three adapters are research previews, not features shipped in a product.

## Closing

v0.2 was retrained from the base model and, on the sealed set, scored higher than the earlier 5-step adapter on PickScore, CLIP-H and SigLIP 2, with text rendering one prompt lower. The editing adapter keeps more of the source, is weaker on style and color edits, and follows instructions less than the official model. The next version of the editing adapter targets style and color edits and instruction following.

To try them, follow the usage section on each model card. For v0.2 the key is the scheduler replacement; for the editing adapter it is 512x512, 4 steps and guidance 1.0.

- [ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2) (Qwen Research License, non-commercial)
- [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1) (Apache-2.0)
- [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1) (Qwen Research License, non-commercial)

*All numbers in this post come from the respective Hugging Face model cards.*
