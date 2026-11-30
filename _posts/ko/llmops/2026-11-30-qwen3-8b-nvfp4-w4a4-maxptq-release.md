---
title: "Qwen3-8B를 가중치·활성값 모두 4비트로: MaxPTQ 체크포인트 공개"
seo_title: "Qwen3-8B NVFP4 W4A4 MaxPTQ 체크포인트 공개"
seo_description: "다키클라우드가 Qwen3-8B를 NVIDIA ModelOpt 공식 max 보정 레시피로 NVFP4 W4A4 양자화해 Hugging Face에 공개했습니다. B200 한 장에서 디코드 TPOT 0.67배, 동시 32 처리량 1.33배, 크기 0.39배였고, 봉인 평가의 네 관문을 통과했습니다. 열화와 측정하지 않은 항목도 함께 정리합니다."
excerpt: "Qwen3-8B를 가중치와 활성값 모두 4비트로 줄인 체크포인트를 공개했습니다. B200에서 토큰당 디코딩은 BF16보다 빠르고 크기는 0.39배입니다. 대신 중국어·영어 지식 문항에서 정확도를 잃었고, 첫 토큰은 더 늦습니다."
date: 2026-11-30
lang: ko
tags:
  - quantization
  - nvfp4
  - w4a4
  - modelopt
  - qwen3
  - b200
  - vllm
  - llm-serving
permalink: /ko/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/
categories: [llmops, product]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/"
---

![Qwen3-8B를 가중치와 활성값 모두 NVFP4로 양자화한 MaxPTQ 체크포인트 공개 요약입니다.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-title.webp)
*Qwen3-8B를 가중치와 활성값 모두 NVFP4로 양자화한 MaxPTQ 체크포인트 공개 요약입니다.*

B200 같은 Blackwell GPU를 막 받아 8B 모델을 서빙하려는 팀이라면 비슷한 고민을 합니다. BF16 그대로 올리면 FP4 텐서 코어를 쓰지 못하고 4비트로 줄이면 품질이 얼마나 떨어지는지 믿을 만한 숫자를 찾기 어렵습니다. 공개된 양자화 체크포인트는 많지만 개발에 쓴 문항으로 다시 채점한 결과인지 확인하기 어려운 경우도 많습니다.

다키클라우드는 Qwen/Qwen3-8B를 NVIDIA ModelOpt 0.48.0의 공식 max 보정 레시피 그대로 양자화해 Hugging Face에 공개했습니다. 이름은 `ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ`이고 라이선스는 베이스 모델을 따라 Apache-2.0입니다. B200 한 장과 vLLM 0.32.0에서 출력 토큰 하나를 만드는 시간(TPOT)은 BF16의 0.67배, 동시 요청 32개 처리량은 1.33배, 체크포인트 크기는 0.39배였습니다.

이 글에서는 무엇을 어떻게 줄였는지, 개발에 쓰지 않은 봉인 문항에서 BF16 대비 어디까지 지켰고 어디서 잃었는지, 그리고 아직 재지 않은 것이 무엇인지를 차례로 정리합니다.

## 공식 레시피 그대로, 가중치와 활성값을 모두 4비트로 줄였습니다

NVFP4는 NVIDIA Blackwell 세대가 하드웨어로 지원하는 4비트 부동소수점 형식입니다. 값 16개를 한 묶음으로 보고 묶음마다 FP8(E4M3) 스케일을 하나씩 붙여 4비트 값의 범위를 맞춥니다. W4A4는 가중치(W)와 활성값(A)을 모두 4비트로 계산한다는 뜻입니다. 가중치만 4비트로 줄이는 방식과 달리 행렬곱 자체가 FP4 텐서 코어에서 돌아가므로, 메모리뿐 아니라 연산 속도도 함께 노릴 수 있습니다.

양자화 방법은 ModelOpt 0.48.0의 `NVFP4_DEFAULT_CFG`입니다. 보정(calibration)은 양자화 전에 대표 문장을 모델에 흘려 보내 층마다 값의 범위를 재는 단계이고 max 보정은 그 범위를 관측한 최댓값으로 정합니다. 새 알고리즘을 만들지 않고 공식 레시피를 그대로 썼다는 점이 이 체크포인트의 출발점입니다.

달라진 부분은 보정 데이터입니다. NVIDIA 기본값은 cnn_dailymail 512개인데 저희는 Wikipedia 20231101의 영어·중국어·일본어 문서에서 언어당 64개씩, 총 192개를 512토큰 길이로 썼습니다. 출력층(`lm_head`)과 KV 캐시는 BF16으로 남겼습니다.

![MaxPTQ는 선형층 144개 전부를 가중치·활성값 4비트(NVFP4)로 계산하고, 출력층(lm_head)과 KV 캐시는 BF16으로 남깁니다.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-arch.webp)
*MaxPTQ는 선형층 144개 전부를 가중치·활성값 4비트(NVFP4)로 계산하고, 출력층(lm_head)과 KV 캐시는 BF16으로 남깁니다.*

양자화 체크포인트가 실제로 4비트로 계산되는지는 따로 확인해야 합니다. 서빙 엔진이 형식을 인식하지 못하면 조용히 16비트로 되돌아가기도 합니다. 이 체크포인트는 `hf_quant_config.json`을 함께 담고 있어서 표준 vLLM 0.32.0이 별도 플러그인 없이 W4A4 경로를 고릅니다. 선형 단위 144개가 전부 W4A4로 적재됐고 16비트로 되돌아간 단위는 0개였습니다.

## 토큰당 디코딩 시간은 0.67배, 처리량은 1.33배였습니다

속도는 B200 한 장, vLLM 0.32.0에서 BF16과 같은 측정 스크립트로 쟀습니다. 출력 토큰 하나를 만드는 데 걸린 시간(TPOT)은 MaxPTQ가 2.50ms, BF16이 3.71ms였습니다. 사용자가 답을 읽는 속도에 가장 직접 닿는 수치입니다.

![출력 토큰 하나를 만드는 데 MaxPTQ는 2.50ms, BF16은 3.71ms가 걸렸습니다(0.67배).](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-tpot.webp)
*출력 토큰 하나를 만드는 데 MaxPTQ는 2.50ms, BF16은 3.71ms가 걸렸습니다(0.67배).*

같은 차이를 실제 속도로 재생하면 아래와 같습니다. 여기서 한 칸은 요청 하나가 아니라 출력 토큰 하나입니다.

<figure class="fig-video"><video src="/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-race.mp4" poster="/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-race.webp" autoplay muted loop playsinline preload="metadata" aria-label="한 요청이 출력 토큰을 하나씩 만드는 속도를 TPOT 측정값(2.50ms, 3.71ms) 그대로 재생했습니다. 여기서 1건은 요청 하나가 아니라 출력 토큰 하나입니다. 첫 토큰까지의 시간(TTFT)은 MaxPTQ가 BF16보다 깁니다."></video><figcaption>한 요청이 출력 토큰을 하나씩 만드는 속도를 TPOT 측정값(2.50ms, 3.71ms) 그대로 재생했습니다. 여기서 1건은 요청 하나가 아니라 출력 토큰 하나입니다. 첫 토큰까지의 시간(TTFT)은 MaxPTQ가 BF16보다 깁니다.</figcaption></figure>

동시 요청 32개를 넣었을 때 출력 처리량은 초당 10,267토큰으로 BF16의 7,707토큰보다 1.33배 많았습니다. GPU 한 장으로 받을 수 있는 사용자 수를 가늠할 때 쓰는 숫자입니다.

![동시 요청 32개에서 MaxPTQ는 초당 10,267토큰, BF16은 7,707토큰을 냈습니다(1.33배).](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-tput.webp)
*동시 요청 32개에서 MaxPTQ는 초당 10,267토큰, BF16은 7,707토큰을 냈습니다(1.33배).*

체크포인트 크기는 6.42GB로 BF16의 0.39배입니다. 같은 GPU 메모리에 KV 캐시를 더 크게 잡거나 다른 모델을 함께 올릴 여유가 생깁니다.

![MaxPTQ 체크포인트는 6.42GB로 BF16 체크포인트의 0.39배입니다.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-size.webp)
*MaxPTQ 체크포인트는 6.42GB로 BF16 체크포인트의 0.39배입니다.*

반대로 나빠진 수치도 있습니다. 첫 토큰이 나올 때까지의 시간(TTFT)은 BF16보다 높았습니다. 모델 카드에는 이 값을 보고만 했고 최적화하지 않았다고 적었습니다. 짧은 답을 많이 내는 대화형 서비스라면 TPOT 이득보다 TTFT 손해가 더 크게 느껴질 수 있으니, 실제 요청 길이 분포로 다시 재 보셔야 합니다.

## 개발에 쓰지 않은 문항으로 네 관문을 먼저 정했습니다

양자화 모델의 정확도는 평가 문항을 어떻게 골랐는지에 따라 쉽게 좋아 보입니다. 보정 데이터나 후보 선택에 쓴 문항으로 다시 채점하면 그 문항에 맞춘 결과가 나오기 때문입니다. 그래서 어떤 모델도 채점하기 전에, 개발 과정(후보 선정, 보정, 학습)에 한 번도 쓰지 않은 문항만 골라 봉인했습니다. 문항 목록과 선정 시드는 공개하지 않고 목록 파일의 SHA-256만 모델 카드에 남겼습니다.

문항은 공개 벤치마크인 Global-MMLU와 GSM8K에서 뽑았습니다. MMLU는 영어·중국어·일본어 각 1,200문항과 한국어 500문항이고 언어마다 서로 다른 원본 문제를 썼습니다. 수학은 GSM8K 테스트에서 MGSM이 번역한 250문항, 개발에 쓴 500문항, 거의 같은 5문항을 빼고 남은 영어 564문항입니다.

판정 기준도 결과를 보기 전에 정했습니다. BF16 대비 차이의 95% 신뢰구간 하한이 MMLU 전체 −4%p, 한국어 −5%p, 일본어 −5%p, 영어 수학 −3%p보다 위에 있어야 하고 네 관문을 모두 넘어야 공개 후보가 됩니다. 신뢰구간은 문항 단위 짝지은 부트스트랩을 10,000번 돌려 구했습니다.

```mermaid
flowchart TB
    A["개발에 쓰지 않은 문항만 선별<br/>목록 SHA-256만 공개"] --> B["판정 관문 4개 사전 등록<br/>MMLU 전체 −4 · 한국어 −5 · 일본어 −5 · 영어 수학 −3 (%p)"]
    B --> C["BF16 · MaxPTQ 채점<br/>B200×1 · vLLM 0.32.0 · greedy · thinking 끔"]
    C --> D{"네 관문의 95% CI 하한이<br/>모두 기준 위인가"}
    D -->|"예"| E["공개 후보<br/>Hugging Face 공개"]
    D -->|"아니오"| F["공개하지 않음"]
```

결과는 네 관문 모두 통과였습니다.

| 축 | 문항 수 | BF16 | MaxPTQ | 차이(%p) [95% CI] | 관문 |
|---|---|---|---|---|---|
| MMLU 전체 | 4,100 | 65.63 | 62.93 | −2.71 [−3.83, −1.61] | −4.0 ✅ |
| MMLU 한국어 | 500 | 54.60 | 53.80 | −0.80 [−3.80, +2.20] | −5.0 ✅ |
| MMLU 일본어 | 1,200 | 59.75 | 58.50 | −1.25 [−3.33, +0.83] | −5.0 ✅ |
| 영어 수학(의미 채점) | 564 | 92.38 | 92.91 | +0.53 [−1.42, +2.48] | −3.0 ✅ |
| MMLU 영어(보고만) | 1,200 | 72.75 | 69.58 | −3.17 [−5.08, −1.25] | ⚠️ 관문 밖 |
| MMLU 중국어(보고만) | 1,200 | 69.00 | 64.50 | −4.50 [−6.50, −2.42] | ⚠️ 관문 밖 |

같은 봉인 문항에서 NVIDIA가 공개한 `nvidia/Qwen3-8B-NVFP4`(@ccd10a8)도 함께 채점했습니다. MMLU 전체는 MaxPTQ가 0.29%p 높았지만 신뢰구간이 [−0.81, +1.34]로 0을 포함하므로 차이가 입증되지 않았습니다. 두 체크포인트는 보정 데이터, KV 캐시 정밀도, ModelOpt 버전이 서로 다릅니다. 그래서 이 비교는 알고리즘 비교가 아니라 체크포인트 비교로 읽어야 합니다.

![MaxPTQ는 BF16보다 2.71%p 낮았고(95% CI −3.83~−1.61), 사전에 정한 −4%p 관문은 통과했습니다. NVIDIA 공식 체크포인트와의 차이는 입증되지 않았습니다.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-mmlu.webp)
*MaxPTQ는 BF16보다 2.71%p 낮았고(95% CI −3.83~−1.61), 사전에 정한 −4%p 관문은 통과했습니다. NVIDIA 공식 체크포인트와의 차이는 입증되지 않았습니다.*

## 가장 크게 잃은 곳은 중국어와 영어 지식 문항입니다

관문을 통과했다고 손실이 없다는 뜻은 아닙니다. 봉인 평가에서 가장 크게 떨어진 축은 관문 밖에 둔 중국어 MMLU(−4.5%p)와 영어 MMLU(−3.2%p)였습니다. 두 축 모두 신뢰구간이 0을 포함하지 않으므로 실제 열화로 봐야 합니다. 중국어나 영어 지식 질의응답이 주된 용도라면 이 손실을 먼저 따져 보셔야 합니다.

한국어와 일본어는 봉인 평가에서 개발 세트보다 작게 떨어졌습니다. 개발 세트에서는 한국어 −4.6%p, 일본어 −3.2%p였습니다. 한국어는 500문항뿐이라 신뢰구간이 약 ±3%p로 넓습니다. "한국어는 열화가 없다"고 읽으시면 안 됩니다.

형식을 지키는 능력도 조금 약해졌습니다. 마지막 줄에 `Answer:` 형식으로 답을 적지 못한 비율이 BF16 3.55%에서 6.56%로 3.01%p 늘었습니다. 반면 동등한 숫자 표기를 정답으로 인정하는 의미 채점에서는 수학 정확도가 신뢰구간 안에서 원본과 차이가 없었습니다. 정해진 출력 형식을 파싱하는 파이프라인이라면 형식 검증과 재시도를 두시는 것이 좋습니다.

나머지 점검 지표는 원본과 같았습니다. 최대 길이에 걸려 잘린 응답 비율은 BF16과 같았고(차이 0.0%p), 유한하지 않은 로그 확률은 나오지 않았습니다.

## 표준 vLLM으로 바로 띄울 수 있습니다

Blackwell GPU와 vLLM이 있으면 별도 변환 없이 바로 쓸 수 있습니다. 아래는 모델 카드의 빠른 시작 코드입니다. 평가와 같은 조건을 맞추려면 thinking 모드를 끄고 greedy 디코딩(temperature 0)으로 돌립니다.

```python
from vllm import LLM, SamplingParams

llm = LLM("ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ", max_model_len=8192)
msgs = [{"role": "user", "content": "What is the capital of France?"}]
out = llm.chat(msgs, SamplingParams(temperature=0, max_tokens=256),
               chat_template_kwargs={"enable_thinking": False})
print(out[0].outputs[0].text)
```

체크포인트에 ModelOpt NVFP4 설정이 들어 있어서 Blackwell에서는 vLLM이 W4A4 경로를 자동으로 고릅니다. Blackwell 이전 GPU에서는 W4A4로 돌아가지 않습니다. 저장소에는 파일마다 SHA-256을 적은 `SHA256SUMS`와 집계 수치만 담은 `eval_results.json`이 있으니, 받은 파일이 공개본과 같은지 먼저 확인하실 수 있습니다.

## 쓰기 전에 알아둘 다섯 가지

첫째, 검증 조건이 좁습니다. B200 한 장, vLLM 0.32.0, thinking 모드 끔, greedy 디코딩에서만 확인했습니다. 다른 GPU 수, 다른 vLLM 버전, 샘플링 디코딩에서는 결과가 달라질 수 있습니다.

둘째, 재지 않은 능력이 많습니다. 지시 이행(IFEval), 긴 문맥, 도구 호출, 안전성, 한국어 수학, 자유 생성 품질, thinking 모드는 평가하지 않았습니다. 4지 선다 MMLU 점수를 지켰다고 해서 자유 생성 품질까지 지켜졌다고 볼 수는 없습니다.

셋째, 수학 결과는 영어만 다룹니다. 564문항 모두 영어 GSM8K 문항이므로 다국어 수학 결과로 인용하면 안 됩니다.

넷째, 봉인 평가도 오염에서 자유롭지 않습니다. 문항이 공개 벤치마크에서 나왔으므로 베이스 모델이 사전학습 중에 봤을 가능성은 배제할 수 없습니다. 개발 과정의 누수는 막았지만 사전학습 노출까지 막은 비공개 벤치마크는 아닙니다.

다섯째, 첫 토큰 지연은 BF16보다 나쁩니다. TPOT과 처리량 이득은 출력이 길고 동시 요청이 많을 때 크게 드러납니다. 프롬프트가 길고 답이 짧은 작업이라면 직접 재 보고 고르셔야 합니다.

## Metis의 Blackwell 서빙 후보로 보고 있습니다

다키클라우드의 Metis는 모델 서빙과 양자화, 라우팅을 맡는 추론 제품입니다. 고객이 온프렘이나 소버린 환경에 Blackwell GPU를 들여온다면 같은 카드로 더 많은 요청을 받으려면 FP4 텐서 코어를 실제로 쓰는 체크포인트가 필요합니다. MaxPTQ는 표준 vLLM이 플러그인 없이 W4A4로 읽기 때문에 서빙 이미지를 따로 고칠 필요가 없습니다.

이번 공개에서 더 중요하게 본 것은 공개 절차입니다. 판정 관문을 결과보다 먼저 봉인하고 개발에 쓰지 않은 문항으로만 채점하고 열화한 축과 재지 않은 축을 모델 카드 앞쪽에 적었습니다. 숫자가 좋아 보이는 축만 골라 보여 주면 쓰는 쪽이 자기 업무에 맞는지 판단할 근거가 사라지기 때문입니다.

Paxis 위에서 도는 업무 자동화 에이전트는 한 작업에 모델을 여러 번 부릅니다. 토큰당 디코딩 시간과 GPU 한 장의 처리량이 곧 에이전트 한 번 실행의 비용이 됩니다. 다만 이 체크포인트는 도구 호출과 지시 이행을 아직 평가하지 않았으므로, 에이전트 경로에 넣기 전에 그 두 축을 먼저 재야 합니다.

## 끝으로

`ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ`는 Qwen3-8B를 공식 ModelOpt max 보정 레시피로 W4A4 양자화한 연구용 공개본입니다. B200 한 장에서 TPOT 0.67배, 동시 32 처리량 1.33배, 크기 0.39배를 얻었고 개발에 쓰지 않은 봉인 문항에서 BF16 대비 네 관문을 모두 넘었습니다. 대신 중국어와 영어 지식 문항에서 정확도를 잃었고 첫 토큰은 늦어졌습니다.

Blackwell GPU가 있다면 위 코드로 띄운 뒤, 실제 서비스 요청 몇백 개를 BF16과 나란히 돌려 TTFT와 형식 실패율부터 비교해 보시길 권합니다. 그 두 숫자가 여러분의 작업에서 받아들일 만하면 TPOT과 처리량 이득을 그대로 가져갈 수 있습니다.

- 모델: [ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ](https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ) (Apache-2.0, 베이스 [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B))
- 수치 출처: 위 저장소의 모델 카드(README.md, MODEL_CARD.ko.md)와 `eval_results.json`
