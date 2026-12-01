---
title: "자동 배정이 아니라 후보 3개를 고르는 모델: ThakiEdu-Classifier-KO-568M-Top3 공개"
seo_title: "ThakiEdu-Classifier-KO-568M-Top3-v0.1: 한국어 행정 문서 담당 부서 Top-3 추천 분류기"
seo_description: "568M 인코더 분류기가 봉인 holdout 1,000건에서 정답 부서를 상위 3개 안에 넣은 비율은 0.9833(3 seed 평균)입니다. 1순위 정답률은 0.8743, macro F1 은 0.6839 라 자동 배정에는 쓰지 않습니다."
excerpt: "568M 인코더 분류기가 봉인 holdout 1,000건에서 정답 부서를 상위 3개 안에 넣은 비율은 0.9833(3 seed 평균)입니다. 1순위 정답률은 0.8743, macro F1 은 0.6839 라 자동 배정에는 쓰지 않습니다."
date: 2026-12-02
tags:
  - text-classification
  - korean
  - public-administration
  - top-k
  - onnx
  - research-preview
permalink: /ko/research/thakiedu-classifier-top3-department-recommendation/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-classifier-top3-department-recommendation/"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 후속 글입니다. 전체 구성은 [ThakiEdu 만들기](/tech-blog/ko/research/building-thakiedu-model-ecosystem/)에서 볼 수 있습니다.*

행정기관과 교육청에는 매일 많은 문서가 들어오고 담당자는 문서를 읽고 어느 부서가 처리할지 정합니다. 문서가 많으면 이 분류에 시간이 들고 부서를 잘못 정하면 문서가 부서 사이를 오가며 처리가 늦어집니다. 모델이 문서를 읽고 바로 부서를 정해 주면 편하겠지만, 1순위가 틀리면 그 문서는 다른 부서에 갔다가 되돌아와야 합니다.

그래서 이번에 공개하는 모델은 부서를 정하지 않습니다. 한국어 행정 문서를 읽고 **담당 부서 후보 3개를 추천**하고 담당자가 그중에서 고릅니다. 봉인 holdout 1,000건에서 정답 부서가 상위 3개 안에 든 비율은 3 seed 평균 **0.9833** 입니다. 같은 모델의 1순위 정답률은 0.8743, 부서별 성능을 고르게 반영하는 macro F1 은 0.6839 입니다. 자동 배정에는 모자란 수치이므로 사람 확인 없이 문서를 배정하는 용도로 쓰지 않습니다. 이 글은 그 판단의 근거와 약한 부서를 함께 정리합니다.

모델: [ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

![ThakiEdu-Classifier-KO-568M-Top3 타이틀 카드](/assets/images/thakiedu-classifier-top3-department-recommendation-fig-title.webp)

## 문서 한 건을 읽고 부서 후보 3개를 돌려줍니다

모델은 `BAAI/bge-m3` 인코더(약 568M 파라미터) 위에 출력 11개를 단 분류기입니다. 입력은 `[문서 제목] {제목}` 다음 줄에 `[문서 본문] {본문}` 을 붙인 형식이고 최대 512 토큰을 읽습니다. 출력 로짓 11개 가운데 상위 3개를 후보로 보여 줍니다.

부서 라벨은 데이터셋의 문서 분류 11종입니다. 공공행정, 과학기술, 국토관리, 기타, 농축수산, 문화관광, 법률, 사회복지, 산업고용, 식품건강, 환경기상입니다. 특정 기관의 조직도가 아니라는 점은 미리 적어 둡니다.

![부서 Top-3 추천 입력과 출력 예시](/assets/images/thakiedu-classifier-top3-department-recommendation-fig-io.webp)
*설명을 위해 새로 쓴 문서 예시입니다. 확률은 형식 예시이며 실측값이 아닙니다.*

## 자동 배정과 Top-3 추천은 요구하는 정확도가 다릅니다

자동 배정은 1순위 하나가 곧 결과입니다. 1순위 정답률 0.874 는 문서 8건 중 1건 꼴로 다른 부서에 간다는 뜻입니다. 앞선 실험에서 자동 배정 기준을 따로 세워 두었고 이 모델은 그 기준에 못 미쳤습니다.

Top-3 추천은 정답이 후보 3개 안에만 있으면 담당자가 바로 고를 수 있습니다. 그래서 공개 기준을 "봉인 holdout 3 seed 평균 top-3 정확도 0.98 이상"으로 학습 전에 정했고 모델을 그 용도에 맞춰 공개했습니다.

![자동 배정과 Top-3 추천의 흐름 비교](/assets/images/thakiedu-classifier-top3-department-recommendation-fig-arch.webp)
*자동 배정은 1순위 오류가 그대로 잘못된 배정으로 이어집니다. Top-3 추천은 담당자가 후보 3개 중에서 고르므로 1순위 오류를 사람이 걸러 냅니다.*

## 봉인 holdout 1,000건에서 top-3 0.9833 이었습니다

평가 기준은 사전등록했고 결과를 본 뒤 바꾸지 않았습니다. 학습은 51,456건, 봉인 holdout 은 학습과 분리한 1,000건입니다. 레시피(가중 교차 엔트로피, 2 epoch, 학습률 2e-5, 배치 32, 최대 길이 512)를 고정하고 seed 3개(42, 7, 123)를 결과로 고르지 않고 평균했습니다. 공개 체크포인트는 학습 전에 정한 seed 42 입니다.

| 지표 | 3 seed 평균 | 공개 seed 42 |
|---|---|---|
| **Top-3 정확도** (기준 0.98 이상) | **0.9833** (0.980 / 0.987 / 0.983) | 0.980 |
| Top-1 정확도 | 0.8743 | 0.886 |
| Macro F1 | 0.6839 | 0.7032 |

![봉인 holdout 지표 막대 그래프](/assets/images/thakiedu-classifier-top3-department-recommendation-fig-bars.webp)
*정답이 상위 3개 안에 드는 비율은 0.98 을 넘지만, 1순위 정답률과 macro F1 은 그보다 낮습니다.*

top-3 와 top-1 의 차이가 이 모델을 추천용으로 공개한 이유입니다. macro F1 이 낮은 이유는 아래 부서별 표에서 드러납니다.

## 문서가 적은 부서는 훨씬 약했습니다

holdout 1,000건 중 465건이 공공행정입니다. 전체 top-3 는 이 부서가 끌어올리고 문서가 적은 부서의 약점은 평균에 묻힙니다.

| 부서 | holdout n | seed 42 top-1 | seed 42 top-3 | 3 seed 평균 top-1 | 3 seed 평균 top-3 |
|---|---|---|---|---|---|
| 공공행정 | 465 | 0.929 | 0.991 | 0.915 | 0.995 |
| 식품건강 | 167 | 0.904 | 0.976 | 0.924 | 0.982 |
| 사회복지 | 163 | 0.841 | 1.000 | 0.814 | 0.996 |
| 기타 | 62 | 0.823 | 0.984 | 0.812 | 0.984 |
| 법률 | 49 | 0.918 | 0.980 | 0.925 | 0.973 |
| **국토관리** | 31 | **0.677** | **0.774** | 0.656 | 0.839 |
| 환경기상 | 22 | 0.864 | 0.955 | 0.818 | 0.924 |
| 문화관광 | 21 | 0.762 | 0.952 | 0.683 | 0.968 |
| 농축수산 | 15 | 0.867 | 1.000 | 0.822 | 1.000 |
| **산업고용** | 5 | **0.200** | 0.800 | 0.200 | 0.800 |
| **과학기술** | 0 | 측정 안 됨 | 측정 안 됨 | - | - |

공개 seed 의 국토관리 top-3 는 0.774 입니다. 국토관리 문서 4~5건 중 1건은 후보 3개 안에도 정답이 없습니다. 산업고용은 holdout 문서가 5건뿐이라 수치가 불안정합니다. 과학기술은 holdout 문서가 0건이라 정확도를 모릅니다. 공개 seed 는 holdout 문서 8건을 과학기술로 예측했는데 8건 모두 다른 부서 문서였고 이것도 macro F1 을 낮췄습니다.

## CPU 용 ONNX 는 FP32 만 넣었습니다

`onnx/model_fp32.onnx` 와 `onnx/model_fp32.onnx_data` 를 같은 폴더에 두고 onnxruntime 으로 CPU 추론을 할 수 있습니다. 예제는 `examples/infer_onnx.py` 이고 onnxruntime 과 tokenizers 만 필요합니다.

| 형식 | top-3 | PyTorch 대비 top-1 일치 | CPU 지연 p50 / p95 (배치 1, 4스레드) |
|---|---|---|---|
| ONNX FP32 (포함) | 0.980 | 1.000 | 422 / 669 ms |
| ONNX INT8 (미포함) | 0.979 | 0.988 | 153 / 270 ms |

INT8 은 더 빠르지만 사전등록한 기준(top-3 0.98 이상, top-1 일치 0.99 이상)에 못 미쳐 넣지 않았습니다. FP32 의 top-3 0.980 도 기준 경계값이며 1,000건 중 1건 차이입니다.

```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

repo = "ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1"
tok = AutoTokenizer.from_pretrained(repo)
model = AutoModelForSequenceClassification.from_pretrained(repo).eval()

text = "[문서 제목] 학교 앞 횡단보도 신호등 설치 요청\n[문서 본문] 등하굣길 학생 안전을 위해 …"
with torch.no_grad():
    logits = model(**tok(text, truncation=True, max_length=512, return_tensors="pt")).logits[0]
print([model.config.id2label[i] for i in logits.argsort(descending=True)[:3].tolist()])  # 후보 3개
```

예시 문서는 설명을 위해 새로 쓴 문장입니다.

## 쓰기 전에 알아 둘 다섯 가지

**자동 배정용이 아닙니다.** Top-1 0.874, macro F1 0.684 입니다. 화면에 후보 3개를 보여 주고 담당자가 고르는 흐름에서만 쓰십시오.

**소수 부서는 따로 확인하십시오.** 국토관리 top-3 0.774(seed 42), 산업고용 n=5, 과학기술은 측정하지 못했습니다. 이 부서로 추천된 문서는 결과를 한 번 더 확인하는 편이 안전합니다.

**데이터 원천이 하나입니다.** 공공 행정 문서 데이터셋 1종으로 학습·평가했습니다. 다른 기관, 다른 연도, 시민이 직접 쓴 민원처럼 모양이 다른 문서로의 일반화는 재지 않았습니다.

**짧은 공지나 구어체 입력은 '기타'로 쏠립니다.** 공개 전 짧은 예시 공지 몇 건으로 비공식 확인을 했을 때 의도한 부서가 후보 3개에 없는 경우가 있었습니다. 평가가 아니므로 수치로 주장하지 않습니다.

**n 이 작은 부서의 수치는 seed 에 따라 흔들립니다.** 위 부서별 표에서 seed 42 와 3 seed 평균의 차이가 그 폭을 보여 줍니다.

## 공개 뒤 새 환경에서 다시 내려받아 확인했습니다

공개 저장소(MIT)에는 가중치, 토크나이저, 부서명을 채운 `config.json`, FP32 ONNX, 예제, 파일별 sha256 목록(`release_manifest.json`), holdout 집계(`eval/holdout_summary.json`)가 있습니다. 학습 잡은 라벨을 `LABEL_i` 로 저장했고 공개 전에 `id2label` 만 한국어 부서명으로 채웠습니다. 가중치는 바꾸지 않았습니다.

공개 뒤 인증 정보가 없는 새 환경에서 익명으로 내려받아 가중치와 ONNX 파일의 sha256 이 기록값과 같은지 확인했습니다. 설명용 문서 4건에서 PyTorch 와 ONNX FP32 의 1순위가 4건 모두 같았고 로짓 최대 차이는 9e-06 이었습니다. 4건은 동작 확인이지 성능 지표가 아닙니다.

## 끝으로

이 모델은 문서마다 부서 후보 3개를 내고 정답이 그 안에 드는 비율이 봉인 holdout 에서 0.9833 이었습니다. 1순위만으로 배정할 만큼 정확하지는 않으므로, 다키클라우드는 이 모델을 담당자가 최종 결정을 내리는 행정 문서 분류 화면의 추천 기능으로 검토합니다. 다음 실험은 소수 부서의 라벨 품질을 점검하고 독립 원천 데이터를 보강하는 것입니다. 직접 써 본다면 자기 기관 문서 수십 건으로 top-3 정확도와 부서별 재현율을 먼저 재 보는 것을 권합니다.

## 데이터 출처와 이용 조건

- AI 허브(AI-Hub) — 행정 문서 대상 기계독해 데이터(569): 문서 분류 필드를 학습·평가에 썼습니다. 데이터 재배포 불가, 신청자 본인 내부 이용. 이 글과 모델 저장소에는 원본·재가공 데이터·샘플·평가 문항이 없고 학습한 가중치와 집계 수치만 공개합니다.
- 베이스: `BAAI/bge-m3`(MIT). 베이스 저작권은 원저작자에게 있습니다.
- 시리즈: [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) · [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/) · [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/) · [4편 1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/) · [5편 전체 구조](/tech-blog/ko/research/building-thakiedu-model-ecosystem/) · [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- 함께 공개한 글: [리랭커 v0.2](/tech-blog/ko/research/thakiedu-reranker-v02-serving-negatives/) · [안전 분류기 INT8](/tech-blog/ko/research/thakiedu-safety-int8-onnx-cpu/) · [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)
