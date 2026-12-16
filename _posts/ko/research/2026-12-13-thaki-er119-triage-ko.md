---
title: "119 신고 전사 분류기, 긴급도 ‘상’을 ‘하’로 분류한 12.9%"
seo_title: "119 신고 전사 분류기, 긴급도 ‘상’을 ‘하’로 분류한 12.9% | ThakiCloud"
seo_description: "Thaki-ER119-Triage-KO는 학습에 쓰지 않은 광주 지역 통화에서 기준 모델보다 높은 평균 점수를 얻었지만, 가장 위험한 오분류가 남았습니다."
excerpt: "Thaki-ER119-Triage-KO는 학습에 쓰지 않은 광주 지역 통화에서 기준 모델보다 높은 평균 점수를 얻었지만, 가장 위험한 오분류가 남았습니다."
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
permalink: /ko/research/thaki-er119-triage-ko/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thaki-er119-triage-ko/"
---

긴급도가 높은 119 신고를 가장 낮은 등급으로 분류한다면 평균 점수가 조금 올랐다는 사실이 얼마나 중요할까요? 광주 지역 평가에서 실제로 ‘상’인 통화 가운데 1,057건이 ‘하’로 분류됐습니다. 전체 ‘상’ 통화의 12.9%입니다.

**이 모델은 연구용입니다. 출동 여부나 신고 처리 순서를 정하는 데 사용할 수 없습니다.**

![긴급도가 높은 통화에서 발생한 등급별 오분류](/tech-blog/assets/images/thaki-er119-triage-ko-fig-err.webp)

## 한 통화에서 세 가지를 예측합니다

Thaki-ER119-Triage-KO는 접수요원과 신고자의 대화를 글로 옮긴 자료를 입력받습니다. 음성을 직접 듣지 않으므로 말의 속도나 억양이 전사문에서 사라지면 모델도 그 정보를 이용할 수 없습니다.

| 과제 | 클래스 수 | 라벨 |
|---|---|---|
| 긴급도 (주 과제) | 3 | 상, 중, 하 |
| 재난 대분류 | 4 | 구급, 구조, 기타, 화재 |
| 재난 중분류 | 16 | 심정지, 일반화재, 대물사고, 질병(중증) 등 |

## 다른 지역에서도 같은 수준으로 분류할 수 있을까

광주 통화는 학습에 쓰지 않고 따로 평가했습니다. 긴급도 세 등급의 F1 점수를 같은 비중으로 평균했습니다. 단어 빈도를 이용하는 TF-IDF 방식보다 약 0.02 높았습니다.

| 평가 세트 | 조건 | 이 모델 | TF-IDF | 키워드 | TF-IDF 대비 차이 [95% CI] |
|---|---|---|---|---|---|
| 광주 | 통화 전체 | 0.5388 | 0.5151 | 0.3831 | +0.0237 [0.0174, 0.0301] |
| 광주 | 앞 60초 | 0.5369 | 0.5126 | 0.3783 | +0.0243 [0.0177, 0.0307] |
| 광주 | 앞 30초 | 0.5167 | 0.4732 | 0.3492 | +0.0434 [0.0369, 0.0500] |
| 서울·인천 | 통화 전체 | 0.5974 | 0.5537 | 0.4344 | +0.0437 [0.0347, 0.0528] |
| 서울·인천 | 앞 30초 | 0.5642 | 0.5111 | 0.3879 | +0.0531 [0.0442, 0.0628] |

평균은 어느 등급에서 어떤 방향으로 틀렸는지 알려주지 않습니다. 후속 모델을 비교할 때는 같은 통화를 대상으로 ‘상’을 ‘하’로 분류한 건수와 반대로 과대평가한 건수를 함께 공개해야 변화가 보입니다.

## 연구 데이터를 다룰 때

공개 저장소의 예시는 입력 형식을 보여 주려고 만든 가상 대화입니다. 실제 전사문은 AI 허브에서 별도로 이용 신청해야 합니다. 모델 가중치에 적용한 CC BY 4.0 조건이 통화 자료에 그대로 적용되는 것은 아닙니다.

```python
# pip install torch transformers safetensors huggingface_hub sentencepiece
from huggingface_hub import hf_hub_download
import importlib.util, sys

path = hf_hub_download("ThakiCloud/Thaki-ER119-Triage-KO", "er119_triage.py")
spec = importlib.util.spec_from_file_location("er119_triage", path)
mod = importlib.util.module_from_spec(spec)
sys.modules["er119_triage"] = mod
spec.loader.exec_module(mod)

m = mod.ER119Triage("ThakiCloud/Thaki-ER119-Triage-KO")  # GPU가 있으면 bf16 autocast
turns = [  # (화자, 시작 ms, 문장). 화자 0 = 접수요원, 1 = 신고자
    (0, 0, "..."),
    (1, 3000, "..."),
]
print(m.predict(turns))               # 통화 전체
print(m.predict(turns, cutoff_s=30))  # 앞 30초 안에 시작한 발화만
```

**출처**

- [ThakiCloud/Thaki-ER119-Triage-KO](https://huggingface.co/ThakiCloud/Thaki-ER119-Triage-KO)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/thaki-er119-triage-ko-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/thaki-er119-triage-ko-fig-bars.webp)
- [입출력 예시](/tech-blog/assets/images/thaki-er119-triage-ko-fig-io.webp)

</details>
