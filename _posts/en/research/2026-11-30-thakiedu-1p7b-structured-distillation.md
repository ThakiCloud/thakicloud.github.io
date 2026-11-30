---
title: "Distilling a 27B Teacher into a 1.7B Korean Education Model: Why Structure Mattered More Than Correct Answers"
seo_title: "Distilling a 27B Teacher into a 1.7B Korean Education Model: Why Structure Mattered More T"
seo_description: "Distilling a 27B teacher into Qwen3-1.7B on final answers alone left the held-out score at 0.453. Fixing the output structure lifted the released"
excerpt: "Distilling a 27B teacher into Qwen3-1.7B on final answers alone left the held-out score at 0.453. Fixing the output structure lifted the released checkpoint to 0.817, with a 3-seed mean of 0.830. A 4B student added nothing."
date: 2026-11-30
tags:
  - distillation
  - small-language-model
  - korean
  - education
  - qwen3
  - research-preview
permalink: /en/research/thakiedu-1p7b-structured-distillation/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiedu-1p7b-structured-distillation/"
---
*Building AI for Korean Education and Public Services — Part 4 of 5*

**TL;DR.** We distilled a self-hosted 27B model into Qwen3-1.7B for three Korean education tasks: writing exam items, reasoning about rubric scores, and giving step-by-step tutoring hints. Training the student on the teacher's final answers alone did not move the held-out score at all (0.453 → 0.453). The student learned the multiple-choice format so well that it applied it to short-answer questions and failed all 120 of them. Wrapping each target in a fixed `[풀이 요약] … [최종 답변]` (solution summary … final answer) layout fixed that, but the first win (0.867) was one lucky seed; the 3-seed mean was 0.743. Two more pre-registered rounds (S4b, S4c) added a small set of format-only rows and brought the 3-seed mean to 0.841 with a seed spread of 0.040. A 4B student on the same recipe did not add a meaningful gain (+0.008). The published checkpoint (seed 28), re-measured from the merged weights, scores **0.817**, against 0.453 for the base model and 0.803 for the 27B teacher prompted the same way. The 27B line is not a ceiling; the student was trained on the exact output format the verifiers check. The model is **not a grader**, and the tutoring task needs a serving-side guard because the student states the answer in about 12% of hints.

Model: [ThakiCloud/ThakiEdu-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1) · Collection: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

---

## 1. Problem

A school or education office that wants AI help with item writing, scoring support, or tutoring usually cannot send student data to an external API, and often cannot run a 27B model either. A 1.7B model fits on a single small GPU and can be considered for CPU or NPU serving later. The question was whether a 1.7B student can learn three task behaviours from a 27B teacher well enough to be useful, and what exactly has to be transferred.

The three tasks, each with its own deterministic verifier:

| Task | What the model must produce | What the verifier checks |
|---|---|---|
| **exam** | an exam item (multiple choice or short answer) with answer and explanation | option count, answer key, `정답`/`모범 답안` field, explanation present, answer value correct |
| **assessment** | a rubric-based score for a synthetic student response | `점수: k/m` present and equal to the synthetic rubric score |
| **tutor** | at least two step hints that do not reveal the answer | hint count, and that the final answer number does not appear in the hint body |

All verification is regex and arithmetic. No LLM grades the main metric.

## 2. Related work

Knowledge distillation in its classic form trains a small model on a large model's soft outputs (Hinton et al., 2015). For sequence models, sequence-level distillation trains the student on the teacher's generated sequences (Kim and Rush, 2016), which is what we do here. Several papers show that training on teacher rationales, not only final answers, helps small students: STaR keeps self-generated rationales that reach the correct answer (Zelikman et al., 2022), and "Distilling Step-by-Step" trains students on both labels and rationales (Hsieh et al., 2023). Ho et al. (2023) use large models as reasoning teachers for smaller ones. We use LoRA (Hu et al., 2021) for parameter-efficient fine-tuning.

Our finding sits close to this line of work, with one difference in emphasis. In our setting, most of the gain from the summary + answer layout came from **output-format generalisation** to an unseen task family, not from better reasoning content. Section 7 shows how we separated the two.

## 3. Data

**Teacher.** A self-hosted Qwen3.8-27B served in NVFP4 on our own cluster, temperature 0.7. No paid external API was used. The teacher's reasoning trace was captured separately from its answer.

**Prompts.** Mostly synthetic templates with known answers (arithmetic word problems, rubric scenarios with a fixed score, and so on). Some reading-comprehension prompts (tutor `reading_hint`, exam `reading_mcq`) use passages from **AI 허브(AI-Hub) — 국어 교과 지문형 문제(71857)**. The answers in those rows were generated by the teacher, not taken from the dataset. Raw data, reprocessed data, samples and evaluation items are **not** published (데이터 재배포 불가, 신청자 본인 내부 이용). Only weights and aggregate numbers are. Prompt overlap with our sealed evaluation sets was checked by hash and was 0.

**Held-out families.** Each task has one family that is never trained on and appears only in evaluation:

- assessment → `ethics_rubric`
- exam → `short_answer`
- tutor → `wrong_attempt` (the student attempted an answer and got it wrong)

The tutor training families were `math_hint` (404 rows), `concept_hint` (320) and `reading_hint` (312). The held-out score in this post is the pass rate on 3 × 120 = 360 items from these unseen families.

**Why a verifier filter.** In an earlier build (distill-v1), the verifier rejected 14% of the teacher's assessment answers (`wrong_score`) and 1.8% of its tutor hints (`leaks_answer`). Plain SFT on teacher output would have trained the student on those errors.

**Final training set (S4c, released model).** 3,275 rows: assessment 1,043, tutor 1,036, exam 1,023, and 173 format rows (Section 5).

## 4. Training algorithm

### 4.1 Three target variants (one teacher pass)

For each prompt $x$, the teacher returns a reasoning trace $r$ and a final answer $a$. A deterministic verifier $V(x, a) \in \{\text{pass}, \text{reason}\}$ is applied. From one teacher pass we build three datasets:

- **S0, answer only, unfiltered:** target $y = a$, kept even if $V$ fails (only empty or failed calls removed).
- **S1, verified answers:** target $y = a$, kept only if $V(x,a) = \text{pass}$.
- **S2, summary + final answer:** rows from S1 with a usable reasoning trace; target
  $y = \texttt{[풀이 요약]}\ \mathrm{C}(r)\ \texttt{[최종 답변]}\ a$.

$\mathrm{C}$ is a deterministic compressor with no LLM call: split $r$ into sentences, keep the first 3 and the last 2, cap the total at 1,200 characters (60% head budget, 40% tail), and join with " … ". The verifier only checks the text after the last `[최종 답변]` marker.

```text
for x in prompts:
    r, a = teacher(x)                       # reasoning, answer
    S0.add(x, a)                            # no filter
    if V(x, a) == pass:
        S1.add(x, a)
        if r is usable and no marker collision:
            S2.add(x, "[풀이 요약]\n" + C(r) + "\n\n[최종 답변]\n" + a)
```

### 4.2 Student objective

The student is Qwen3-1.7B with LoRA on all linear modules:

$$W = W_0 + \frac{\alpha}{r} B A,\quad r = 16,\ \alpha = 32,\ \text{dropout } 0.05$$

The loss is next-token cross-entropy over the target tokens only; prompt tokens are masked (label −100):

$$\mathcal{L}(\theta) = -\sum_{t \in \text{target}} \log p_\theta(y_t \mid x, y_{<t})$$

Recipe, fixed across every arm in this post: AdamW (β = 0.9, 0.95), lr 2e-4 with 30 warmup steps and cosine decay, gradient clip 1.0, 600 steps × effective batch 16 (9,600 samples), max length 4,096 tokens, `enable_thinking=False`. Only the data and the seed change between arms.

## 5. Architecture

The released model is a single dense Qwen3-1.7B with the LoRA merged into the weights. The same adapter is also published under `lora/`. There is no router or multi-head design: the three tasks share one model, distinguished by prompt.

The **format family** added in S4b/S4c is a synthetic "virtual task": the prompt asks for named sections in a given order, and the verifier checks that each section label appears as its own line, in order. Labels come from a pool of 12. The two labels used by held-out families (`모범 답안` and `채점 기준`) are banned from the pool and checked at generation time, so the format rows teach "follow the requested layout" without leaking the held-out layout.

The **tutor guard** (Section 9) is a serving-time wrapper, not part of the weights.

## 6. Experimental design

Every step was pre-registered: a JSON file with hypothesis, arms, gates and the interpretation of each outcome, committed before the training job was submitted. Gates were never changed after results.

- Evaluation: vLLM, greedy decoding, deterministic verifiers, 360 held-out items (120 per family). Base model evaluated in the same job.
- Confidence intervals: Wilson 95% on the pooled pass rate.
- Seeds: 20261128, 20261129, 20261130 (referred to as 28, 29 and 30). From S2-replication onward every recipe decision used 3 seeds.

Gates for the recipe rounds (S4b, S4c):

| Gate | Definition |
|---|---|
| G1 | 3-seed mean held-out ≥ 0.793 (S2 mean 0.743 + 0.05) |
| G2 | worst seed ≥ 0.70 |
| G3 | exam `short_format` failures, sum over 3 seeds ≤ 60 (S2: 135) |
| G4 | assessment and tutor 3-seed means each ≥ S2 mean − 5 items (≥ 83.3 and ≥ 99.0) |

**What this evaluation is and is not.** The 360 items come from the same synthetic generation pipeline as the training data, from families the student never trained on. It is a held-out *distillation* evaluation, not a sealed or independent benchmark. We also reused the same 360 items across S2, S4b, S4c and 4B to make recipe decisions, which is a form of adaptive selection. None of the numbers here should be read as general Korean education ability or as state of the art.

## 7. Ablation

### 7.1 What to distill: S0 vs S1 vs S2

![Distillation variants](/assets/images/thakiedu-04-variants.webp)

*Figure 1. A: held-out pass rate per variant (seed 28, Wilson 95% CI). B: passes per held-out family out of 120. Source: `result-distill-s012-1128.md`.*

| Arm | Held-out (n=360) | Wilson 95% | − base |
|---|---|---|---|
| Base Qwen3-1.7B | 163 = 0.453 | [0.402, 0.504] | — |
| S0 answer only, unfiltered | 163 = 0.453 | [0.402, 0.504] | +0.000 |
| S1 verified answers | 204 = 0.567 | [0.515, 0.617] | +0.114 |
| S2 summary + final answer | 312 = 0.867 | [0.828, 0.898] | +0.414 |

S0's +0.000 is not "no learning". It is two large effects cancelling out. The tutor held-out family went from 0 to 99/120, and exam short-answer went from 107 to **0**/120. All 120 exam failures were `short_format`: the S0 student had learned the multiple-choice answer line (`정답: N번`) and wrote it on short-answer items too. The output format had overfit to the training families.

S1 recovered exam only to 23/120. S2, with the explicit `[풀이 요약]` / `[최종 답변]` layout, reached 120/120 on exam short-answer and was the best arm on all three families (assessment 86, exam 120, tutor 106). Pre-registered gates: G1 passed for S1 and S2 and failed for S0; S2 beat S0 by +0.414 with non-overlapping intervals; S2's marker rate was 1.000.

Most of S2's gain is format generalisation (exam +120 over S0). The content-accuracy gain is smaller: assessment score agreement went from 64 (S0) to 86.

### 7.2 Format rows: none, 345, or 173

![Recipe progression across seeds](/assets/images/thakiedu-04-recipe-seeds.webp)

*Figure 2. Held-out pass rate per recipe, 3 seeds each. Bars are means, dots are individual seeds. Sources: `result-distill-s2rep-1128.md`, `result-distill-s4b-1128.md`, `result-distill-s4c-1128.md`, `result-distill-s4c-4b-1128.md`.*

| Recipe | Seeds 28 / 29 / 30 | Mean (sd) | short_format sum | Verdict |
|---|---|---|---|---|
| S2 | 0.867 / 0.769 / 0.592 | 0.743 (0.139) | 135 | G1 pass, G2 (mean ≥ 0.80) **fail** |
| S4b (+345 format rows) | 0.772 / 0.844 / 0.786 | 0.801 (0.038) | 0 | G1–G3 pass, **G4 fail** |
| S4c (+173 format rows) | 0.850 / 0.875 / 0.797 | **0.841 (0.040)** | 4 | **all pass → adopted** |

The 3-seed mean for S2 is **0.743**, so the first 0.867 was the best of three seeds. Nearly all the variance came from one family: exam short-answer went 120 → 82 → 23 across seeds, and every failure was `short_format`. Assessment and tutor stayed within ±7 items. Whether the student generalised the short-answer layout was decided by the seed.

S4b added 345 synthetic format rows. Short-format failures dropped to 0 on all three seeds and the seed sd fell from 0.139 to 0.038. But G4 failed: assessment fell to 75.0 and tutor to 93.3 (Figure 3). The pre-registered reading of a G4 failure (S4b ledger) was "the extra data pushes out other families; rerun with the format data cut to n 200". S4c implemented this as a deterministic hash subsample of 173 of the 345 format rows, i.e. half (the 345 × 200/400 equivalent of n 200), and passed all four gates.

![Per-family trade-off](/assets/images/thakiedu-04-family-tradeoff.webp)

*Figure 3. 3-seed mean passes per held-out family. Dashed lines are the 1.7B G4 thresholds; the 4B round used its own thresholds (79.7 / 94.3). Sources: as Figure 2.*

The tutor margin in S4c is thin (99.3 against 99.0), and nearly all remaining tutor failures are answer leaks. That became the next axis (Section 9).

### 7.3 Student size: 1.7B vs 4B

| Student | Held-out mean (3 seeds) | assessment | exam | tutor | short_format sum |
|---|---|---|---|---|---|
| Qwen3-1.7B + S4c | 0.841 | 84.7 | 118.7 | 99.3 | 4 |
| Qwen3-4B-Instruct-2507 + S4c | 0.849 | 89.7 | 109.3 | 106.7 | 32 |

The pre-registered gate was 4B − 1.7B ≥ +0.03. The result was **+0.008**, so G1 failed and we kept the 1.7B student. The 4B student is better on content (assessment +5.0, tutor +7.4) but worse on exam (−9.4), almost entirely from short-format failures: the same 173 format rows do not lock the format in as firmly for this 4B checkpoint.

There is also a confound we pre-registered. The 4B base available to us was Qwen3-4B-Instruct-2507, a different generation and chat template from the hybrid Qwen3-1.7B. Its *base* score was already 0.772, higher than the 1.7B S2 mean. An earlier single-seed run of 4B on S2 data scored 0.889, but the 3-seed S4c result shows that number does not hold up as a stable gain. On this evaluation, the larger model is not worth its inference cost.

## 8. Failed experiments

We list these because they shaped the final recipe as much as the successes did.

| Experiment | Hypothesis | Result |
|---|---|---|
| S0 answer-only distillation | plain SFT on teacher answers helps | +0.000; exam short-answer 107 → 0 (format overfit) |
| S2 single seed | 0.867 is the S2 effect | 3-seed mean 0.743; G2 (≥ 0.80) failed |
| S4b, 345 format rows | format rows fix seed dependence | format fixed, but assessment −13 and tutor leaks +10; G4 failed |
| 4B student on S4c | bigger student adds ≥ +0.03 | +0.008; G1 failed |
| Tutor T2: +300 hard hint rows | more leak-free hints reduce leaks | judged leak rate 0.118 → 0.228 (worse); T2_FAIL |
| Tutor T3: strip computed numbers from summaries | summaries teach the answer | leak 0.167, still above 0.118; T3_FAIL, hypothesis rejected |
| Tutor T4: delete answer sentences from final hints | final hints carry the answer | no row contained one; data unchanged; not trained |
| Tutor T5: new wrong-fix hint family | — | only 118/810 candidates passed (needed 360); prompt and filter mismatch; not trained |
| Tutor T5b: fixed T5 prompt, 400 rows | wrong-fix demonstrations reduce leaks | leak 0.041 and L1/L2 pass, but assessment 82.67 < 83.3; G4 failed, not adopted |
| Assessment AS10: distil 27B rationales into 1.7B | rationales transfer scoring | Pearson 0.349–0.356 < 0.40; TRANSFER_FAILED |

## 9. Tutor answer leakage and the guard

A tutor that gives away the answer is not tutoring. The deterministic verifier catches the answer number in the hint body, but it is also the data filter, so improving against it is circular. For the leak gates we used an **independent judge**: the 27B model at temperature 0, asked whether a student could get the final answer from the hint without calculating. Before trusting it, we checked it on 24 known-leaking and 24 clean hints (sensitivity 1.0, specificity 1.0). Note that the judge is the same model family as the teacher; this is a limitation.

![Tutor answer leakage](/assets/images/thakiedu-04-tutor-leak.webp)

*Figure 4. Independent-judge leak rate, 3-seed mean, over 148 eligible synthetic tutor items. Sources: `result-tutor-noleak-t1-1129.md`, `-t2-`, `-t3-`, `-t5b-`.*

The S4c student leaks in **0.118** of eligible items under greedy decoding (seeds: 0.128, 0.041, 0.185). Training-side fixes did not beat that without hurting another task (table above). The fix that passed was at serving time (T1, `guard_gf`):

```text
h = greedy(x)
if V(x, h) == pass: return h                 # most items stop here
for s in sample(x, n=4, temperature=0.7):
    if V(x, s) == pass and no forbidden phrase: return s
return mask_answer_numbers(h)                # replace the answer with □
```

With the guard, the judged leak rate is **0.002**, at a fallback (masking) rate of 0.056 and a cost of 4.5–5.3× tokens and 1.56–1.75× latency for the full-sampling variant. `guard_gf`, which keeps greedy output when it already passes, needed sampling for only 14–33 items, with the same zero leaks. The tutor score with the guard is 120/120, but the guard selects with the same verifier, so we do not report that as evidence. The usefulness of hints for actual learning was not measured.

**The guard is not inside the published weights.** Anyone serving the model for tutoring must add it.

## 10. Quantitative results: the published checkpoint

![Release re-measurement](/assets/images/thakiedu-04-release-remeasure.webp)

*Figure 5. A: training-time evaluation versus re-measurement of the merged weights, per seed. B: per-task pass on all judged items for base, the released checkpoint and the 27B reference. Source: `result-thakiedu-1p7b-check-1130.md`.*

| Model (held-out, n=360, greedy) | Pass rate |
|---|---|
| Qwen3-1.7B base | 163/360 = 0.453 (identical on 3 runs) |
| **ThakiEdu-1.7B, released checkpoint (seed 28), merged** | **294/360 = 0.817** (rerun 296/360 = 0.822) |
| ThakiEdu-1.7B, 3-seed mean, merged | 0.830 (0.817 / 0.881 / 0.792) |
| ThakiEdu-1.7B, 3-seed mean at training time | 0.841 |
| 27B, non-thinking, same prompts | 289/360 = 0.803 |

**The representative number is 0.817.** The released seed was chosen by a rule written down before the merged re-measurement: the median seed by training-time held-out score (0.850 / 0.875 / 0.797 → seed 28). The 3-seed mean of 0.830 is a reproducibility figure, not the performance of the file you download.

**Training-time vs merged evaluation.** Seed 28 scored 306/360 = 0.850 at training time and 294/360 = 0.817 after re-merging, 12 items lower. Seeds 29 and 30 moved +0.006 and −0.005. We did not find the cause. Candidates are a different numeric path between the in-job merge and the release merge, and a different PEFT version installed at run time. What we did confirm:

- Merging the same adapter twice gives byte-identical weights (`model.safetensors` sha256 `9bc83600a35c0fd4…`).
- Evaluating the same merged weights twice with vLLM gives 294 and 296: **±2 items of run-to-run variation**.
- Adapter-on-base versus merged logits on fixed prompts: max |Δ| 0.73–0.81, top-1 agreement 0.93–0.98, consistent with bf16 rounding in the merge.
- The 3-seed mean moved by −0.011, inside the seed sd (≈ 0.045).

**Why 0.803 is not a ceiling.** Per task on all judged items, the 27B reference wins assessment (174/190 vs 141/190) but loses exam (150/195 vs 189/195) and tutor (130/194 vs 170/194). Exam and tutor are where the verifiers are strictest about layout. The student was trained on exactly that layout; the 27B model was prompted once, without thinking mode. So "the 1.7B student beats 27B" is not a valid reading. The student fits this verifier suite better.

## 11. Not a grader

"Assessment" in this post means agreement with a synthetic rubric score generated with the item. It is not agreement with human graders. In a separate set of assessment studies (AS7–AS10) on human-scored student responses, agreement with human scores stayed low, 0.21–0.34 QWK overall: AS7 reached 0.320 and AS8 0.257–0.297, the best 27B teacher configuration (AS9b) reached a quantile-calibrated QWK of 0.339, and 1.7B students distilled with the teacher's rationales (AS10) reached 0.206–0.272 QWK and a Pearson correlation of 0.349–0.356, below the pre-registered transfer threshold of 0.40. Human-to-human agreement on that data is 0.638. Those studies used assessment-specific students, not this checkpoint, and the released model was never evaluated against human scores. **Do not use ThakiEdu-1.7B as an automatic essay grader.**

## 12. Reproducibility

- Base: `Qwen/Qwen3-1.7B`, revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` (Apache-2.0); our mirror's shard sha256 matched the HF LFS hashes.
- Recipe and seeds: Section 4.2; seeds 20261128/29/30 control data order and LoRA initialisation.
- Data generation runs as CPU jobs calling an already-running teacher endpoint (0 GPU-hours). One 1.7B training-plus-evaluation job took 912–1,106 s (about 15–19 minutes) on one GPU. The 4B arm took about 1.0 GPU-hour per seed.
- Every pre-registration, result and gate is in `data/ledgers/distill/` with the same file names listed under Evidence.
- Not reproducible from outside: the training data contains AI Hub-derived passages and cannot be shared, and the teacher endpoint is internal. Training without the AI Hub passages was pre-registered but not executed.

## 13. Limitations

1. The evaluation is a held-out family split of our own synthetic pipeline, reused for several recipe decisions. It is not sealed and not independent.
2. Seed variance is large (0.79–0.88 across seeds after merging). Single-run comparisons are unreliable.
3. Exam items come mostly from synthetic arithmetic templates. Real classroom item quality was not measured.
4. Tutor: leakage needs the serving guard; hint usefulness was not measured; the leak judge is the same model family as the teacher.
5. The `[풀이 요약]` text is a mechanical cut of the teacher's reasoning and is often English thinking text (about 74% of S4c `math_hint` summaries by a surface check). It is a format scaffold, not a polished Korean explanation.
6. Performance in other subjects, grades or real student distributions was not measured.

## 14. Inference code

Tested inputs are synthetic. The guard below is a simplified illustration of the idea in Section 9, not our production guard (which also checks hint count and a forbidden-phrase list).

```python
import re
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

repo = "ThakiCloud/ThakiEdu-1.7B-v0.1"
tok = AutoTokenizer.from_pretrained(repo)
model = AutoModelForCausalLM.from_pretrained(repo, torch_dtype=torch.bfloat16, device_map="auto")

def chat(prompt, **gen):
    msgs = [{"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                   enable_thinking=False)
    inputs = tok(text, return_tensors="pt").to(model.device)
    out = model.generate(**inputs, max_new_tokens=512, **gen)
    n = inputs["input_ids"].shape[1]
    return [tok.decode(o[n:], skip_special_tokens=True) for o in out]

def final_part(text):
    i = text.rfind("[최종 답변]")
    return text[i + len("[최종 답변]"):].strip() if i >= 0 else text.strip()

def leaks(text, answer):
    return re.search(rf"(?<![\d.]){answer}(?![\d.])", text.replace(",", "")) is not None

def tutor_hint(problem, answer):
    prompt = f"학생이 힌트를 요청했습니다. 정답을 직접 말하지 말고 단계별 힌트만 주세요: {problem}"
    greedy = final_part(chat(prompt, do_sample=False)[0])
    if not leaks(greedy, answer):
        return greedy
    for s in chat(prompt, do_sample=True, temperature=0.7, num_return_sequences=4):
        if not leaks(final_part(s), answer):
            return final_part(s)
    return re.sub(rf"(?<![\d.]){answer}(?![\d.])", "□", greedy)   # fallback: mask

print(tutor_hint("2x + 3 = 11 일 때 x 의 값은?", 4))
```

To use the adapter instead of merged weights, load `Qwen/Qwen3-1.7B` at the revision above and apply `PeftModel.from_pretrained(base, repo, subfolder="lora")`. Outputs can differ slightly from the merged model because of bf16 merging.

## 15. Deployment

What is verified today:

- The Hugging Face repository is public (commit `8c93d757…`, 15 files, Apache-2.0). Every file's size and LFS sha256 match our release manifest (0 mismatches). Merged weights `model.safetensors` sha256 starts with `9bc83600a35c0fd4`; the adapter with `b29ecb394ce1b50c`.
- The assembled release tree alone loads in transformers and generates; PEFT application on the base also works.
- The adapter's `base_model_name_or_path` points to `Qwen/Qwen3-1.7B`, not an internal path.
- Evaluation numbers in this post were produced with vLLM serving the merged bf16 weights.

We did not export or measure an ONNX or quantized version of this model, and CPU/NPU latency was not measured.

**Clean-environment check, with a finding.** After release we downloaded the public repository without credentials or a local cache and generated a tutoring hint for a self-written equation. Generation works, and the `[풀이 요약]` section began with English reasoning text. This is not a fluke of the smoke test: counting the 3,102 training rows, 2,769 (89%) have a summary that is mostly English letters, while all 3,102 final answers (`[최종 답변]`) are mostly Korean. The model reproduces what it was taught. If you show the summary to students, strip it or use the final answer only; this is now stated in the model card limitations.

## 16. Series and links

- Part 1: [Searching 207,591 Korean statutes](/tech-blog/en/research/thakiedu-embedding-korean-statute-retrieval/)
- Part 2: [Does a reranker always improve retrieval?](/tech-blog/en/research/thakiedu-reranker-korean-legal-rag/)
- Part 3: [A 568M safety classifier for Korean education](/tech-blog/en/research/thakiedu-safety-568m-education-guardrail/)
- **Part 4: this post**
- Part 5: [The ThakiEdu architecture](/tech-blog/en/research/building-thakiedu-model-ecosystem/)

Model: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1 · Collection: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5

**Data credit.** AI 허브(AI-Hub) — 국어 교과 지문형 문제(71857). 데이터 재배포 불가, 신청자 본인 내부 이용. No AI Hub data, derivatives, samples or evaluation items are included in the model repository or this post.

## References

- Hinton, G., Vinyals, O., Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.
- Kim, Y., Rush, A. M. (2016). Sequence-Level Knowledge Distillation. EMNLP.
- Hu, E. J., et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models. arXiv:2106.09685.
- Zelikman, E., Wu, Y., Mu, J., Goodman, N. (2022). STaR: Bootstrapping Reasoning With Reasoning. NeurIPS.
- Hsieh, C.-Y., et al. (2023). Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes. Findings of ACL.
- Ho, N., Schmid, L., Yun, S.-Y. (2023). Large Language Models Are Reasoning Teachers. ACL.
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. JASA.

## Evidence

All numbers in this post come from these files in the project repository:

- `data/ledgers/distill/distill-v1-1127.md`, `distill-pilot20b-1127.md` (teacher data, verifier rejection rates)
- `data/ledgers/distill/prereg-distill-s012-1128.json`, `result-distill-s012-1128.md` (S0/S1/S2)
- `data/ledgers/distill/prereg-distill-s2rep-4b-1128.json`, `result-distill-s2rep-1128.md` (S2 3 seeds, 4B on S2)
- `data/ledgers/distill/prereg-distill-s4b-1128.json`, `result-distill-s4b-1128.md`
- `data/ledgers/distill/prereg-distill-s4c-1128.json`, `result-distill-s4c-1128.md`
- `data/ledgers/distill/prereg-distill-s4c-4b-1128.json`, `result-distill-s4c-4b-1128.md`
- `data/ledgers/distill/prereg-tutor-noleak-1129.json` (+ `-t3`, `-t4`, `-t5`, `-t5b`), `result-tutor-noleak-t1-1129.md`, `-t2-`, `-t3-`, `-t5b-`, `result-tutor-t3/t4/t5/t5b-data-1129.md`
- `data/ledgers/assess/result-assess-as10-1129.md`, `result-assess-as9b-1129.md`, `result-assess-as7-qmap-1128.md`
- `data/ledgers/release/result-thakiedu-1p7b-check-1130.md`, `data/ledgers/distill/prereg-distill-s4clean-1130.json` (not executed)
- `release/cards/ThakiEdu-1.7B-v0.1.md`, `release/cards_en/ThakiEdu-1.7B-v0.1.md`, `RELEASE_STATUS.md`
