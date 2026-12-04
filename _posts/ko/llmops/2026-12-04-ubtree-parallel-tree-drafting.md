---
title: "한 번에 여러 갈래를 쓰는 스펙뎃리브, UBTree"
excerpt: "inclusionAI가 MIT 라이선스로 공개한 UBTree. unigram 후보와 bigram 선택자로 여러 토큰 경로를 병렬로 드래프트하고 타겟이 트리를 한 번에 검증합니다. SGLang 네이티브 지원, 학습 코드와 체크포인트까지 열려 있습니다."
seo_title: "UBTree 병렬 트리 드래프팅, 스펙뎃리브의 여러 갈래 전략"
seo_description: "inclusionAI의 UBTree: unigram proposer와 bigram selector로 트리 드래프트를 만들고 타겟 모델이 한 pass로 검증하는 스펙뎃리브. 논문, SGLang 네이티브 코드, 학습 레시피, 체크포인트 공개 내용과 확인 과정을 정리합니다."
date: 2026-12-04
last_modified_at: 2026-12-04
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - speculative-decoding
  - sglang
  - inference
  - llm-serving
  - qwen
  - inclusionai
categories:
  - llmops
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/ubtree-parallel-tree-drafting/"
---

텍스트를 쓰는 GPU는 한 토큰을 기다리는 데 시간을 씁니다. LLM의 답변은 토큰 하나씩 쓰여지는데, 타겟 모델이 한 토큰을 뽑을 때마다 전체 forward pass를 한 번 돌립니다. 그 사이 GPU의 큰 연산 능력은 절반 이상 유휴로 있고, 화면의 커서만 깜빡입니다.

에이전트 환경에서는 이 기다림이 곧 비용입니다. 에이전트 루프는 하나의 작업에서 모델에 수십 번을 호출하는데, 디코딩이 느리면 작업 전체 예산이 대기 시간으로 깎입니다. 서빙 쪽에서는 이 벽을 깨려고 오래전부터 스펙뎃리브라는 이름을 붙인 기법들을 써 왔습니다.

12월 2일 inclusionAI가 **UBTree**를 MIT 라이선스로 오픈소스했습니다. 단일 경로가 아니라 여러 토큰 경로를 병렬로 드래프트하는 스펙뎃리브 방식입니다. 논문(arXiv 2609.39972)뿐 아니라 SGLang 네이티브 인퍼런스 코드, 학습 코드, Qwen3.8-27B와 Ling-3.0 계열의 드래프트 체크포인트까지 공개했습니다.

추론 스택을 돌리거나 에이전트 실행 비용을 매기는 분이라면, 서빙에 어떤 스펙뎃리브를 올릴지 결정하기 위해 읽을 글입니다. 핵심 결론을 먼저 말하면, 위치당 토큰 하나만 추측하던 단일 경로 드래프터의 천장은 고엔트로피 구간이었고, UBTree는 여러 후보 경로를 한 번에 쓰고 한 번에 검증하는 구조로 그 약점을 뒤집었습니다. 그리고 코드, 학습 레시피, 가중치가 전부 열려 있어 우리 스택에서 검증하는 길이 열려 있습니다.

![UBTree: Parallel Tree Drafting via Unigram and Bigram Models for Speculative Decoding (arXiv 2609.39972)](/assets/images/ubtree-parallel-tree-drafting-fig-title.webp)
*UBTree: Parallel Tree Drafting via Unigram and Bigram Models for Speculative Decoding (arXiv 2609.39972)*

## 쉽게 말하면

타겟 모델을 지하철의 신호 센터라고 생각합시다. 기존 드래프터는 노선 한 가지를 그려서 "이 노선 되죠?"를 물어보던 운영사였습니다. 뒤에 나온 병렬 드래프터는 한 노선 위 여정역을 한 번에 많이 적지만, 그래도 노선은 한 가집니다.

UBTree는 노선 여러 가지를 한 번에 그립니다. 같은 도착지까지 갈 수 있는 후보가 64개 있다면, 그중 "다음 구간과 잘 이어지는" 12가지를 골라서 노선도 하나에 올립니다. 신호 센터는 그 노선도를 한 번 훑어보고, 실제로 이어지는 노선만 승인합니다. 이어지지 않은 노선은 버립니다. 승인된 노선들이 함께 앞으로 가고, 거기서부터 다시 새 노선도를 그립니다.

이 비유는 글 끝까지 그대로 씁니다. 후보 노선은 드래프트 토큰이고, 노선도는 드래프팅 트리이며, 신호 센터의 한 번 검증이 트리 검증이고, 한 번에 몇 개 노선이 승인됐는지가 acceptance length입니다.

## 단일 경로가 천장이던 이유

용어부터 한 문장. 스펙뎃리브(speculative decoding)는 작은 드래프터가 앞으로의 토큰을 미리 짐작하고, 타겟 모델이 한 번의 forward pass로 그 짐작을 일괄 검증하는 방식입니다. 맞으면 토큰 하나에 들이는 시간에 여러 토큰을 얻고, 답의 품질은 그대로입니다.

최근의 병렬 드래프터, DFlash와 그 후속 DFlash2는 이 구조를 한 걸음 밀었습니다. 토큰을 순서대로 짐작하지 않고, 미래 15개 위치를 한 번의 패스로 병렬 예측합니다. 다만 위치당 후보는 여전히 하나입니다. 단일 경로 16개 토큰입니다.

이 단일 경로에 한계가 있습니다. 타겟 모델의 분포가 특정 위치에서 엔트로피가 높을 때, 즉 정답이 여러 갈래로 갈 수 있을 때, 드래프터의 한 후보가 타겟의 선택과 일치할 확률이 급격히 떨어집니다. 창작 글, 선택지가 많은 코드, 갈래가 많은 답변에서 드래프트가 기각당하고 속도 이득이 줄어듭니다. UBTree 논문은 이 한계를 정면으로 짚습니다. 타겟 분포의 엔트로피가 오르면 드래프트 다양성 부족 때문에 병렬 드래프터의 성능이 저하된다고 보고합니다.

![기존 병렬 드래프터는 위치당 토큰 하나씩 16개의 단일 경로를 만듭니다. UBTree는 위치당 후보 64개를 내고 bigram selector로 인접 쌍을 점수화해, 검증 예산(64노드) 안에서 깊이당 최대 12개의 갈래를 남기는 트리를 만듭니다. 타겟 검증은 둘 다 한 pass.](/assets/images/ubtree-parallel-tree-drafting-fig-arch.webp)
*기존 병렬 드래프터는 위치당 토큰 하나씩 16개의 단일 경로를 만듭니다. UBTree는 위치당 후보 64개를 내고 bigram selector로 인접 쌍을 점수화해, 검증 예산(64노드) 안에서 깊이당 최대 12개의 갈래를 남기는 트리를 만듭니다.*

UBTree의 답은, 위치마다 후보를 여러 개 세우고 그 인접 조합으로 트리를 만드는 것입니다. unigram proposer가 위치마다 후보 64개를 독립적으로 예측합니다. unigram은 각 토큰 자체의 점수를 뜻합니다. bigram selector는 그 인접 후보 쌍이 얼마나 자연스럽게 이어지는지, 즉 전이 점수를 계산합니다. bigram은 쌍의 점수를 뜻합니다. 이 두 네트워크의 점수를 합쳐 검증 예산 안에서 이어지는 갈래만 남기면 트리가 됩니다.

트리는 예산이 엄격합니다. Qwen3.8-27B 생산 프로필 기준으로, 위치당 후보 64개, 깊이 15, 깊이당 최대 12 갈래, 총 노드 64개 이내입니다. 타겟 모델은 이 트리를 forward pass 한 번으로 전체 검증합니다.

```mermaid
flowchart TB
    A["타겟 모델 히든 상태<br/>64층 중 5층 선택 추출"] --> B["unigram proposer<br/>위치당 후보 64개 병렬 생성"]
    B --> C["bigram selector<br/>인접 후보 쌍 전이 점수 (rank 256)"]
    C --> D["트리 구성 (pruned)<br/>예산 64노드 · 깊이당 최대 12 갈래"]
    D --> E["타겟 검증<br/>트리 전체를 한 번의 forward로 확인"]
    E -->|"수용된 경로 커밋"| F["수용 토큰 출력"]
    F --> A
```

위 흐름이 릴리스 코드가 구현하는 한 바퀴입니다. 드래프터는 타겟의 64층 전체를 계산하지 않습니다. 5개 층(5, 19, 33, 47, 61)의 히든 상태만 골라 받아 예측합니다. 드래프트 네트워크 자체도 5층(hidden 5120)으로 작고, 파라미터는 약 18.4억 개입니다. 타겟의 임베딩과 출력 헤드를 그대로 쓰므로 드래프트 체크포인트에는 어휘 테이블이 들어 있지 않습니다.

![같은 prompt와 타겟 히든 상태에서 DFlash2는 토큰 하나씩 이어지는 단일 경로를, UBTree는 64노드 트리를 만듭니다. 타겟은 한 번의 forward pass로 확인해 수용 토큰을 돌려 줍니다.](/assets/images/ubtree-parallel-tree-drafting-fig-io.webp)
*같은 prompt와 타겟 히든 상태에서 DFlash2는 토큰 하나씩 이어지는 단일 경로를, UBTree는 64노드 트리를 만듭니다. 타겟은 한 번의 forward pass로 확인해 수용 토큰을 돌려 줍니다.*

## 845 tok/s: 노선도 한 장에 여러 후보 노선

UBTree 수치의 핵심은 트리 구조보다 학습 방식에 있습니다. unigram proposer는 표준 크로스 엔트로피(예측 분포와 타겟 분포의 차이를 재는 손실)로 학습합니다. bigram selector는 다른 손실로 학습합니다. top-K 후보 지원집합 안에서만 계산된 정규화 forward KL(두 분포의 거리를 재는 척도)을, 고온 샘플링된 데이터로 맞춥니다.

고온 학습이 핵심입니다. 낮은 온도(그리디)에서는 타겟이 보여 주는 경로가 하나입니다. selector가 배울 수 있는 것도 그 한 경로뿐입니다. 온도를 올리면 타겟이 여러 대안 경로를 보여 주어서, selector는 "이 갈래도, 저 갈래도 타겟이 실제로 쓰는 경로다"를 배웁니다. 논문은 이걸 tree-native training이라 부릅니다. greedy 경로 너머의 감독으로 그럴듯한 대안 갈래를 장려하고, 트리 검증에서 추가 토큰이 수용될 확률을 높입니다.

![Qwen3.8-27B(TP8)는 DFlash2 660.99에서 UBTree 845.18 tok/s로, 평균 처리량이 27.9% 올라갑니다. Ling-3.0은 tiny(TP1)·flash(TP4) 프로필에서 각각 3.17배·3.43배입니다.](/assets/images/ubtree-parallel-tree-drafting-fig-bars.webp)
*Qwen3.8-27B(TP8)는 DFlash2 660.99에서 UBTree 845.18 tok/s로, 평균 처리량이 27.9% 올라갑니다. Ling-3.0은 tiny(TP1)·flash(TP4) 프로필에서 각각 3.17배·3.43배입니다.*

수치를 정리합니다. 학술 평가(Qwen3-4B, Qwen3-8B, 벤치마크 7종, 단일 Hopper GPU, 배치 1)에서 UBTree는 자기회귀 디코딩 대비 평균 5.84~6.94배 속도 향상, DARTree 대비 28개 비교 전에서 우위를 보고합니다. 생산 규모 평가는 릴리스 README와 HF 카드에 토큰 처리량으로 나옵니다. Qwen3.8-27B(TP8, 동시 요청 1)가 평균 845.18 tok/s, 같은 조건 DFlash2는 660.99 tok/s로 27.9% 차이입니다. Ling-3.0-tiny(TP1)는 1,467.4 tok/s(3.17배), Ling-3.0-flash(TP4)는 1,009.6 tok/s(3.43배)입니다.

수치가 두 갈래로 나온다는 점을 짚어 둡니다. 논문 본문(Table 3)은 다른 조건(TP4)의 speedup(4.78배 대 4.24배)을 보고하고, README의 tok/s 표는 TP8 프로필의 릴리스 수치입니다. 방향은 일치하지만 조건이 다르므로, 인용할 때는 어느 표인지 구분해야 합니다. 이 글의 모든 수치는 대방의 보고 수치이며 우리의 측정이 아닙니다.

<figure class="fig-video"><video src="/assets/images/ubtree-parallel-tree-drafting-fig-race.mp4" poster="/assets/images/ubtree-parallel-tree-drafting-fig-race.webp" autoplay muted loop playsinline preload="metadata" aria-label="릴리스 보고 tok/s(DFlash2 660.99, UBTree 845.18 · TP8 평균)를 토큰 100개 생성 시간으로 환산해 실제 속도로 재생했습니다. 8초 동안 처리한 100토큰 분절 수를 오른쪽 숫자가 셉니다."></video><figcaption>릴리스 보고 tok/s(DFlash2 660.99, UBTree 845.18 · TP8 평균)를 토큰 100개 생성 시간으로 환산해 실제 속도로 재생했습니다. 8초 동안 처리한 100토큰 분절 수를 오른쪽 숫자가 셉니다.</figcaption></figure>

## 릴리스된 트리 빌더 코드를 실제로 돌렸다

저장소를 클론해 릴리스 코드가 실제로 무엇을 하는지 확인했습니다. 라이선스는 MIT(Copyright (c) 2026 The DeepSpec Authors), SGLang 포크 자체는 Apache-2.0을 유지합니다.

Qwen3.8-27B 서빙 프로필(`configs/serving/qwen38-27b.json`)은 TP8, `--max-running-requests 1`, `--speculative-algorithm UBTREE`, 컨텍스트 16K, BF16 가중치, FP32 SSM 상태, full decode CUDA Graphs입니다. `SGLANG_OPT_UBTREE_*` 계열 환경변수 6개(fused tree attention, fused gate-up, parallel tree convolution 등)가 붙어 있는 걸 보면, upstream에 플러그인처럼 붙는 게 아니라 UBTree 전용 커널이 들어간 SGLang 포크임을 알 수 있습니다.

릴리스의 트리 구성 함수(`training/specforge/inference/ubtree/tree.py`의 `build_bigram_tree_cpu`)를 CPU에서, 생산 설정 그대로(pruned, budget 64, width 12) 돌렸습니다. 모델 가중치 없이 인덱스 계산만으로 돌아가는 순수 함수라 Mac에서도 실행됩니다. 결과(run-5.log):

- pruned builder(깊이 4): 48개 노드, 부모당 최대 12자녀, 모든 노드의 부모가 트리 안에 존재(prefix-closed), 같은 입력이 같은 트리를 만듦, 그리고 "최선 단일 경로"(greedy path)가 트리 안에 포함됩니다.
- fixed builder(깊이 15, budget 64): 정확히 64개 노드, 깊이당 약 5개씩 예산이 나뉘며, 랜덤 점수에서는 greedy 경로가 트리 안에 들어간다는 보장이 없습니다.
- 가장 흥미로운 관찰: pruned builder에 깊이 15 랜덤 점수를 주면, 릴리스 코드가 `RuntimeError("Pruned optimized bigram tree is not prefix closed.")`를 던집니다. 갈래의 부모가 없는 트리는 "반려"하는 방어 가드가 있다는 뜻입니다. 실측 selector 점수에서는 보통 걸리지 않지만, 이 동작 자체가 유효하지 않은 트리를 흘려보내지 않는 설계임을 보여 줍니다.

학습 손실 함수(`candidate_restricted_forward_kl`)도 건드려 보았습니다. KL은 전 구간에서 비음수이고, selector와 타겟의 logits가 같으면 0(온도 1)입니다. 온도 0 분기는 같은 logits에서도 KL이 0이 아닙니다. T=0에서 타겟 분포가 최고 후보의 one-hot으로 퇴화하기 때문이며, selector 쪽은 전체 분포를 유지합니다. 생산 설정은 온도 1을 쓰므로 이분기는 엣지 케이스입니다.

전체 처리량 재현(845 tok/s 급)은 B200 GPU 큐 잡이 필요합니다. 로컬 Mac에서 27B급 추론은 금지이므로, 그 재현은 별도 잡으로 분리합니다. 이 글의 수치는 릴리스 보고 수치로 유지됩니다.

## MIT, SGLang 네이티브, 학습 레시피까지

통합은 최근 스펙뎃리브 방법 중 가장 짧습니다. 인퍼런스 설치기가 번들된 SGLang 소스를 editable 패키지로 만듭니다(`python scripts/install.py inference`). 서빙은 한 명령입니다.

```bash
CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 \
  python scripts/serve.py qwen38-27b \
  --target-model-path /path/to/Qwen3.8-27B \
  --draft-model-path /path/to/Qwen3.8-27B-UBTree-B16-release
```

드래프트 체크포인트(1.84B, BF16, 3.68GB)는 홀로 서빙할 수 없습니다. HF 카드의 문장 그대로, "The draft alone does not provide a text-generation service." 토크나이저, 임베딩, 출력 헤드를 전부 타겟이 제공합니다. 배포 단위는 타겟+드래프트 묶음이 되고, 드래프트는 타겟당 3.68GB의 옵션입니다.

학습 코드도 전부 공개되어 있습니다. `training/`에 SpecForge 기반 학습 소스가 있고, 레시피는 YAML(Qwen3-4B/8B instruct·reasoning)로 제공됩니다. 데이터는 "target-regenerated responses"입니다. 타겟 모델 자신이 다시 써 낸 응답으로 학습한다는 뜻입니다. Qwen3.8-27B용 드래프트는 OpenPerfectBlend 프롬프트 집합에서 타겟이 재생성한 응답으로, Ling3 계열은 250만 샘플(15B 토큰) SFT 코퍼스에서 재생성한 응답으로 학습됩니다. 드래프터의 품질이 타겟의 자기 출력 분포에 좌우되므로, 타겟 데이터로 학습하는 것은 선택이 아니라 필수이고, 이 레시피가 그 과정을 재현 가능하게 만듭니다.

기존 병렬 드래프터와의 비교는 표 하나로 정리합니다.

| | 단일 경로 병렬 (DFlash2) | UBTree |
|---|---|---|
| 위치당 후보 | 1개 | 64개 |
| 갈래 | 1줄 (단일 경로) | 깊이당 12 갈래까지의 트리 |
| 학습 대상 | greedy 경로 중심 | 대안 갈래 포함 (tree-native training) |
| 고엔트로피 구간 | 속도 이득 감소 | 갈래로 기각 확률 완화 |
| 동시 요청 | 단일 경로라 단순 | 고동시성 민감, 적응 예산 필요 |
| 공개 범위 | 서빙 코드 | MIT + SGLang 네이티브 + 학습 코드 + 체크포인트 |

## ThakiCloud 제품 적용 시사점

두 렌즈로 봅니다.

ai-platform 렌즈는 직접적입니다. 스펙뎃리브는 서빙에서 "토큰당 GPU-sec"를 깎는 기술입니다. 보고 수치, DFlash2 대비 27.9%가 우리 스택에서도 재현된다면, LLM 워크로드를 서빙하는 고객의 토큰당 서빙 비용이 그만큼 줄어드는 일입니다.

타겟(SGLang)이 이미 우리가 돌리는 인퍼런스 엔진이므로, 통합 비용은 프레임워크 교체가 아니라 프로필 추가에 가깝습니다. 온프렘과 self-hosting 환경에서는 이점이 더 커집니다. GPU를 늘리지 않고 디코딩 시간을 3~6배 줄이는 스펙뎃리브는 비용 효율 논쟁에서 가장 설득력 있는 레버입니다. 다음 단계는 B200 큐에서의 통제 재현입니다. 같은 타겟(Qwen3.8-27B), 같은 하드웨어에서 DFlash2와 UBTree를 같은 프로필로 돌려 acceptance length와 tok/s를 확인하는 것입니다.

Paxis 렌즈는 에이전트 실행 경제성입니다. 디코딩 속도는 에이전트 루프의 비용 하한입니다. 에이전트는 긴 작업을 돌리면서 컨텍스트가 계속 자라는데, 논문의 장기 컨텍스트 평가에서는 acceptance length가 최강 베이스라인 대비 LongBench-v2에서 31.0~39.7%, SWE-bench에서 25.6~29.3% 우위를 보고합니다. "컨텍스트가 길수록, 드래프터의 이점이 커진다"는 방향은 에이전트 워크로드와 잘 맞습니다. Paxis 샌드박스가 하나의 서빙 풀 위에서 에이전트 루프를 많이 돌린다면, 긴 컨텍스트에서 효율적인 드래프터는 루프당 실행의 변위 비용을 낮추는 변수입니다.

## 한계와 반론

먼저 동시성입니다. 릴리스 프로필은 전부 "동시 요청 1개" 프로필입니다. 논문은 "tree drafting is sensitive to very high concurrency"라고 명시하고, 적응형 트리 전략도 미리 찾은 설정에 의존한다고 씁니다. 여러 요청이 들어차는 멀티테넌트 서빙 풀에서는 보고 수치가 그대로 유지되지 않을 수 있고, "인퍼런스 시점에 부하에 따라 트리 크기를 고르는 정책"은 future work로 남겨 두었습니다. 보고 수치와 프로덕션 현실 사이 간극 중 가장 큰 것입니다.

둘째, 수치가 두 갈래라는 점입니다. README tok/s 표(27.9%, 3.43배, 3.17배)는 릴리스 보고 수치이고, 논문 본문표는 다른 조건(TP4)의 speedup입니다. 방향은 일치하지만, 인용할 때 어느 표인지 구분해야 합니다. 제3자의 독립 재현은 아직 없습니다.

셋째, 타겟당 자산이라는 점입니다. 드래프트 체크포인트는 타겟별로 학습되는데, Qwen3.8-27B용과 Ling-3.0 계열용이 각각 있습니다. 새로운 타겟을 쓰려면 그 타겟 데이터로 학습 레시피를 돌려야 합니다. 1.84B로 작지만, 타겟마다 별도의 배포·학습 단위입니다. 컨텍스트 16K 프로필도 마찬가지입니다. 릴리스 프로필의 context-length는 16384이며, 더 긴 컨텍스트의 동작은 논문의 장기 컨텍스트 평가 영역이지, 릴리스 프로필 영역이 아닙니다.

작은 관찰 하나를 더 남깁니다. 릴리스 트리 빌더는 구조화되지 않은 랜덤 점수에서 에러(prefix-closure guard)를 던집니다. 실제 selector 점수에서는 보통 걸리지 않지만, 이 빌더를 직접 쓰는 하류 실험이라면 알아 둘 함정입니다.

## 끝으로

UBTree가 바꾼 것은 스펙뎃리브의 질문입니다. "더 빨리 드래프트할 수 있는가"에서 "여러 갈래를 충분히 드래프트하는가"로. 단일 경로 병렬 드래프터는 속도 문제를 풀었지만 후보 다양성 문제는 남았고, UBTree는 unigram과 bigram 두 네트워크와 tree-native training으로 그 자리를 채웠습니다. MIT 라이선스, SGLang 네이티브 통합, 학습 레시피, 체크포인트까지 열려 있어 검증 비용은 낮습니다.

오늘 할 수 있는 첫 실험은 단순합니다. 지금 서빙에 어떤 스펙뎃리브 알고리즘이 들어 있는지 확인하는 것입니다. DFlash나 DSpark 계열이라면, 같은 하드웨어·같은 타겟에서 "여러 갈래, 한 번 검증" 노선도가 이기는지 측정해 볼 가치가 있습니다. 우리에게 그 측정의 자리 B200 큐입니다. 한 줄로 줄이면, 단일 노선이 천장이던 데서 노선도 한 장에 여러 노선을 올린 순간 스펙뎃리브가 한 걸음 더 나아간 것입니다.

## 출처

- 논문: "UBTree: Parallel Tree Drafting via Unigram and Bigram Models for Speculative Decoding" (Chumeng Liang, Linxuan Wang 외, arXiv 2609.39972, 2026-09-30 제출 / 10-28 개정)
- 코드·서빙: https://github.com/inclusionAI/ubtree (MIT, SGLang 포크 Apache-2.0)
- 드래프트 체크포인트: https://huggingface.co/inclusionAI/Qwen3.8-27B-UBTree (1.84B, BF16)
- 프로젝트: https://www.inclusion-ai.org/ubtree/
