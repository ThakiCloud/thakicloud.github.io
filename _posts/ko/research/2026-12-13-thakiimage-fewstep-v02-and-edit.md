---
title: "ThakiImage로 새 이미지를 만들 때와 원본 일부만 고칠 때"
seo_title: "ThakiImage로 새 이미지를 만들 때와 원본 일부만 고칠 때 | ThakiCloud"
seo_description: "5스텝 생성용 LoRA는 이전 버전보다 선호도 점수가 올랐습니다. 4스텝 편집용 LoRA는 원본을 더 잘 보존했지만 색상과 스타일 변경에는 약했습니다."
excerpt: "5스텝 생성용 LoRA는 이전 버전보다 선호도 점수가 올랐습니다. 4스텝 편집용 LoRA는 원본을 더 잘 보존했지만 색상과 스타일 변경에는 약했습니다."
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
permalink: /ko/research/thakiimage-fewstep-v02-and-edit/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiimage-fewstep-v02-and-edit/"
---

사진 속 모자 색만 바꾸려는데 배경까지 달라지면 곤란합니다. 반대로 새 이미지를 만들 때는 보존할 원본이 없습니다. 이번에 공개한 ThakiImage 어댑터 두 종은 이 차이에 맞춰 기반 모델과 평가 방법을 달리했습니다.

| 항목 | ThakiImage-FewStep-v0.2 | ThakiImage-Edit-FewStep-v0.1 |
|---|---|---|
| 작업 | 텍스트로 이미지 생성 | 이미지 편집 |
| 기반 모델 | Qwen/Qwen-Image-2.1 | black-forest-labs/FLUX.2-klein-4B |
| LoRA 크기 | rank 64, BF16, 335.6MB (모듈 224개) | rank 16, BF16, 37.4MB (모듈 80개) |
| 스텝 | 5스텝, CFG 없음 | 4스텝, guidance 1.0 |
| 평가 해상도 | 1024x1024 | 512x512 |
| 라이선스 | Qwen Research License, 비상업 연구·평가 전용 | Apache-2.0 (기반 모델 라이선스는 별도로 적용) |
| 상태 | Research Release | Research Preview |

## 새 이미지 생성은 같은 5스텝끼리 비교했습니다

학습에 사용하지 않은 프롬프트 300개를 이전 버전과 새 버전에 똑같이 넣었습니다. 생성 스텝은 다섯 번으로 맞췄습니다. 어떤 결과를 더 선호할지 추정하는 지표인 PickScore는 새 버전이 약 0.19 높았습니다. 이 차이를 생성 속도나 사람의 선택 비율로 해석할 수는 없습니다.

| 비교 대상 | PickScore | CLIP-H | SigLIP 2 | 텍스트 정확 일치 (57개 중) | 시드 다양성 (LPIPS) |
|---|---|---|---|---|---|
| Qwen-Image-2.1 40스텝 (참고) | 22.284 | 35.923 | 17.487 | 44 | 0.609 |
| 이전 5스텝 어댑터 (v0.1) | 22.373 | 35.575 | 16.875 | 52 | 0.548 |
| **v0.2, 5스텝** | **22.561** | **36.367** | 17.243 | 51 | 0.575 |
| 이전 어댑터 대비 차이 | +0.188 [+0.095, +0.281] | +0.792 [+0.260, +1.287] | +0.368 [+0.061, +0.663] | -1 (-1.75%p) | +0.027 |
| 40스텝 대비 차이 (공개 기준 아님) | +0.277 [+0.179, +0.371] | +0.444 [-0.095, +0.950] | -0.245 [-0.564, +0.081] | +7 | -0.034 |

![같은 프롬프트에서 생성 방식별로 비교한 선호도 점수](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-fig-bars.webp)

## 일부만 편집할 때는 바뀌지 않은 곳도 봅니다

FLUX.2 [klein] 4B에 편집용 어댑터를 붙이면 원본과의 유사도가 높아졌습니다. 대신 지시에 맞게 이미지를 바꾸는 점수는 낮아졌습니다. 원본에 가까운 결과가 항상 좋은 편집은 아니라는 뜻입니다.

![물체를 교체한 경우의 원본과 편집 결과 비교](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-object.webp)

![스타일을 바꿔야 할 때 원본 보존이 편집을 방해하는 사례](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-style.webp)

| 지표 (어댑터 - 공식) | 평균 | 95% CI (행 부트스트랩) |
|---|---|---|
| 원본 유사도, DINOv2 (높을수록 원본에 가까움) | +0.0629 | [+0.0551, +0.0711] |
| 바뀐 영역 밖 LPIPS (낮을수록 원본에 가까움, 157행) | -0.0053 | [-0.0071, -0.0035] |
| 편집 방향 일치, SigLIP 2 (높을수록 지시를 따름) | -0.0133 | [-0.0229, -0.0039] |
| 편집 마진, SigLIP 2 | -0.0123 | [-0.0145, -0.0101] |

스타일이나 색을 크게 바꾸려면 기본 모델의 결과도 같은 입력으로 비교해 보세요. 물체 밖의 영역을 보존하는 일이 중요하다면 해당 영역을 따로 확대해 보는 편이 좋습니다.

## 생성용 어댑터를 불러올 때 확인할 설정

v0.2는 스텝별 노이즈 수준을 직접 지정합니다. 기본 스케줄러가 이 값을 다시 변환하면 학습 때와 다른 순서로 노이즈가 줄어듭니다. 먼저 저장소의 실행 예제로 결과를 확인한 뒤 파이프라인을 옮기는 편이 안전합니다.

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

두 어댑터의 사용 조건도 다릅니다. 생성용 v0.2는 비상업 연구·평가용으로 공개했고 편집용 v0.1에는 Apache 2.0을 적용했습니다.

## 참고 자료

- [ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2)
- [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1)
- [Qwen-Image-2.1 FewStep 어댑터](/tech-blog/ko/research/qwen-image-fewstep/)
- [그리드 A](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_a.jpg)
- [그리드 B](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_b.jpg)
- [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/thakiimage-fewstep-v02-and-edit-fig-bars-judge.webp)

</details>
