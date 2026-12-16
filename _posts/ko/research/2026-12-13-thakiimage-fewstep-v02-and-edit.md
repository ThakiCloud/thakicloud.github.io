---
title: "ThakiImage로 그림을 만들 때와 고칠 때 달라지는 점"
seo_title: "ThakiImage로 그림을 만들 때와 고칠 때 달라지는 점 | ThakiCloud"
seo_description: "생성 모델은 이전 버전보다 PickScore가 올랐습니다. 편집 모델은 원본을 더 잘 보존했지만 색과 스타일을 바꾸는 지시에는 약했습니다."
excerpt: "생성 모델은 이전 버전보다 PickScore가 올랐습니다. 편집 모델은 원본을 더 잘 보존했지만 색과 스타일을 바꾸는 지시에는 약했습니다."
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

## 새 이미지를 만들 때

Qwen-Image-2.1용 FewStep v0.2는 평가용 프롬프트 300개에서 이전 5단계 버전보다 PickScore가 0.188 높았습니다. 이미지 선호도를 추정하는 지표이므로 모든 종류의 이미지가 개선됐다는 뜻은 아닙니다.

| 비교 대상 | PickScore | CLIP-H | SigLIP 2 | 텍스트 정확 일치 (57개 중) | 시드 다양성 (LPIPS) |
|---|---|---|---|---|---|
| Qwen-Image-2.1 40스텝 (참고) | 22.284 | 35.923 | 17.487 | 44 | 0.609 |
| 이전 5스텝 어댑터 (v0.1) | 22.373 | 35.575 | 16.875 | 52 | 0.548 |
| **v0.2, 5스텝** | **22.561** | **36.367** | 17.243 | 51 | 0.575 |
| 이전 어댑터 대비 차이 | +0.188 [+0.095, +0.281] | +0.792 [+0.260, +1.287] | +0.368 [+0.061, +0.663] | -1 (-1.75%p) | +0.027 |
| 40스텝 대비 차이 (공개 기준 아님) | +0.277 [+0.179, +0.371] | +0.444 [-0.095, +0.950] | -0.245 [-0.564, +0.081] | +7 | -0.034 |

기본 스케줄러에서 단계 수만 5로 바꾸면 같은 설정이 되지 않습니다. 제공된 `inference.py`는 노이즈 수준을 `[1.0, 0.94, 0.8571429, 0.6666667, 0.4]`로 지정하고 dynamic shift를 끕니다. 생성용 v0.2는 **Qwen Research License에 따른 비상업 연구용**입니다.

```bash
pip install -r requirements.txt
python inference.py --adapter thakiimage_fewstep_5step_v0.2.safetensors \
  --prompt 'A neon shop sign that reads "OPEN LATE", rainy night' --out out.png
```

## 사진의 일부만 바꿀 때

FLUX.2 [klein] 4B용 편집 어댑터는 공식 모델보다 원본 유사도가 높았습니다. 다만 사진 전체의 색이나 화풍을 바꾸라는 요청에서는 원래 모습을 유지하는 성향이 오히려 불리했습니다.

왼쪽부터 원본, 공식 모델, 편집 어댑터 결과입니다. 옷걸이를 풍경으로 바꾸는 작업은 두 모델이 비슷했습니다.

![물체 교체 예시. 왼쪽부터 원본, 공식 모델, 어댑터 결과로, 옷걸이를 풍경(wind chime)으로 바꾼 결과가 두 모델에서 비슷합니다.](/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-object.webp)

고리를 빨간색으로 바꾸는 작업에서는 어댑터가 원래 색을 대부분 유지했습니다.

![스타일 편집 예시. 왼쪽부터 원본, 공식 모델, 어댑터 결과로, 공식 모델은 고리를 밝은 빨강으로 바꾸고 어댑터는 거의 바꾸지 않습니다.](/assets/images/thakiimage-fewstep-v02-and-edit-demo-edit-style.webp)

편집용 v0.1의 라이선스는 Apache-2.0입니다. 실제 용도에 맞춰 바꿔야 할 부분과 그대로 남겨야 할 부분을 따로 평가하세요.

## 참고 자료

- [ThakiImage-FewStep-v0.2](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2)
- [ThakiImage-Edit-FewStep-v0.1](https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1)
- [examples_grid_a.jpg](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_a.jpg)
- [examples_grid_b.jpg](https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2/blob/main/samples/examples_grid_b.jpg)
- [Qwen-Image-2.1-FewStep-v0.1](https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1)
