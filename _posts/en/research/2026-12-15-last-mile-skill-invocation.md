---
title: "The Last Mile: The Price of Invoking After the Pick"
seo_title: "The Last Mile: The Cost-Quality Frontier of Skill Invocation Under Correct Routing and the End-to-End Success Decomposition - ThakiCloud Research"
seo_description: "ThakiCloud's unattended agent harness picks one of 2,029 skills per task on a self-hosted H200. This paper prices the last mile after the pick: invoking the chosen skill correctly, conditioned on correct routing. The 86.7% that the right skill lands in the top 5 is a ceiling of end-to-end success, not an estimate; the success that actually completes stays at 18.8~28.7%. The 58.0-point gap splits exactly into 37.8 points of routing headroom and 20.2 points of last mile. The four document handoff policies form a strictly concave cost-quality frontier, and the flip condition that points the next token is 1.71. One top-5 reconfirmation lifts top-1 from 48.9% to 67.8% with 160 tokens and end-to-end success to 39.7%. It is an analytical paper with no new measurements: every number is a closed-form derivation over declared nominal values, and the 2×4×2×2 public audit protocol is the road to re-estimation."
excerpt: "Picking the right skill is not the same as invoking it correctly. The 86.7% that the right skill lands in the top 5 is a ceiling of end-to-end success, not an estimate. The success that actually completes stays at 18.8~28.7%, and the 58.0-point gap splits exactly into 37.8 points of routing headroom and 20.2 points of the last mile after the pick. This paper prices that last mile across the four document handoff policies and points the next token with a flip condition of 1.71 and one 160-token reconfirmation."
date: 2026-12-15
tags:
  - skill-invocation-correctness
  - end-to-end-success-decomposition
  - routing-invocation-execution-factors
  - invocation-context-policy
  - skill-documentation-handoff
  - tool-argument-filling
  - cost-quality-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/last-mile-skill-invocation/"
categories: [research]
author_profile: true
toc: true
---

This post is for anyone who runs unattended agents over a skill registry overnight, or who owns the token ledger of such a harness on a self-hosted H200 GPU.

The harness picks one of 2,029 skills for every task and runs the invoking of that skill overnight, unattended.

Picking the right skill is not enough.

The stage that invokes the picked skill correctly decides how it ends.

The skill-picking stage (routing) has long been priced in fine detail.

The stage that invokes after the pick (invocation) has not.

A paper from the ThakiCloud research team now prices that last mile.

The paper is called The Last Mile.

First, the 86.7% that the right skill lands in the top 5 (recall@5) is a ceiling of end-to-end success.

It is not an estimate. The end-to-end success that actually completes stays at 18.8~28.7%.

Second, the 58.0-point gap splits exactly into 37.8 points of routing headroom and 20.2 points of the last mile after the pick.

Third, the flip condition that points the next token is 1.71.

One top-5 reconfirmation (InvocationRefine) lifts top-1 from 48.9% to 67.8% with 160 tokens, and end-to-end success to 39.7%.

One thing to state up front. This paper is analytical; it has no new measurement.

Every number in the body is a closed-form derivation over declared self-hosted H200 nominal values.

The three figures below are likewise analytical-model results, not measured data.

The public audit protocol that turns these predictions into measurements is inside the paper, and a later section introduces it.

## In plain terms

Think of a recipe book with 2,029 recipes. Picking the right one for today's dish is already priced.

The right recipe lands in the 5 you grab 86.7% of the time, and it is picked first 48.9% of the time.

But picking the recipe does not finish the dish.

You must measure the ingredients to the right amounts and start the first step the recipe instructs.

Handing over more of the recipe helps, at first.

Soon, most of the extra pages are just 'wash the rice' notes.

And every extra page is paid for in tokens.

'The right recipe is in your hand' is a ceiling, not a promise that the dish comes out.

This paper measures the cooking after the pick.

It is a price list for how accurately the cooking starts, and what that accuracy costs in extra tokens.

## What we did

ThakiCloud's unattended deployment runs a self-evolving registry of 2,029 skills.

The night loop adds, edits, and retires skills, so every measurement pins a registry snapshot.

Each skill carries four artifacts.

A search face (name plus one-paragraph description) and an argument schema (typed parameters, required/optional flags, constraints).

A document (the SKILL.md) carries procedural instructions and the instructed first step. Optionally, examples show working invocations: call plus first step.

In recipes: the search face is the title and one-line intro, the schema is the ingredient list with amounts, the document is the step-by-step instruction, and the example is a photo of the finished dish.

An incoming task goes through three stages.

Routing presents a top-5 candidate set (fused hybrid retrieval scores) and commits the top-1 skill.

Invocation emits the call (skill ID plus filled arguments) under the routed skill's search face and the document handoff policy, and performs the first concrete step the document instructs.

Execution runs the remaining steps unattended through to the gold completion check.

![The 3-stage pipeline for one unattended task: routing, invocation, execution](/assets/images/posts/research/last-mile-skill-invocation/fig-pipeline.webp)
*The 3-stage pipeline for one unattended task. Routing picks a skill from the 2,029-skill registry. Invocation fills the skill's arguments under the chosen handoff policy and performs the first concrete step the document instructs. Execution runs the remaining steps unattended. The structure exists so the decomposition charges every failure to exactly one stage. This figure is a conceptual diagram of the pipeline and carries no quantitative claim.*

The subject of this paper is the second stage, the last mile immediately after the routing decision.

A document handoff policy chooses what goes into the invocation prompt besides the task text and the routed skill's search face.

There are four policies. Nothing (∅) adds no context. The schema summary (σ) adds +350 tokens. One working example (F) adds +700 tokens. The full document (D) adds +1,800 tokens.

In the recipe, it is how much of the card you put in the tray.

The invocation model is a 27B-class NVFP4 teacher or an 8B distilled student. Both run self-hosted on an H200 GPU.

The routing stage has already received that treatment.

On the frozen 63-case SRA gold set, top-1 routing is 48.9% and recall@5 is 86.7%.

Tie-breaking and thinking budget are priced. Batch re-ranking, distillation, and the uncertainty-gated cascade are priced too.

The paper asks, given that the correct skill was chosen: how likely is the agent to fill the arguments correctly and follow the document's first step?

How does that probability vary by handoff policy, and what is the invocation token cost?

How much of the success of a completed unattended task is lost in this last mile?

This gap matters for three reasons.

First: end-to-end reliability is a product across stages, and the routing recall numbers cap that product.

The paper proves the bound. If the gold skill must land in the top-1, the ceiling is top-1 routing accuracy; if it suffices that the gold skill merely enters the candidate set, the ceiling is the recall@5 number.

Marketing unattended automation with recall-based numbers systematically overstates the achievable completion rate.

Second: the document handoff is a cost lever with quality returns, a frontier.

Without it, operator decisions get misallocated: the richer document handoff, the invocation examples, the cheaper invocation model.

Third, the risk of a bad invocation is right here. A wrong argument aimed at a live skill is a wrong action.

The error-detection literature shows such errors (wrong value, right type) typically occur in a form invisible to standard call logs.

This paper's position is an explicit one-step upgrade over the standardized function-calling benchmark line.

At the head of that line, the Berkeley Function-Calling Leaderboard (BFCL) scores call format over synthetic standardized tools.

The object measured here is different: document-based invocation of real skills inside a live self-evolving registry.

The scored artifact is not a single JSON call but the first concrete step the skill document instructs, priced in the tokens the document handoff costs.

All declared values used by the comparison are collected in the table below. The body rounds for readability, and the exact values stay in the table and the figure captions.

| Symbol | Meaning | Declared value |
|---|---|---|
| N | registry skills | 2,029 |
| gold set | frozen SRA cases | 63 |
| r1 | routing top-1 accuracy | 48.9% |
| r5 | routing recall@5 ceiling | 86.7% |
| e | completion rate after a correct invocation | 70% |
| q·e (D) | invocation accuracy × completion (full document) | 58.62% |
| r5 - r1 | routing headroom | 37.8 points |
| r1(1 - qe) | last-mile loss (full document) | 20.23 points |
| r5 - S (D) | ceiling excess (full document) | 58.03 points (86.7 - 28.67) |
| p_in | input token rate | $0.40/Mtok |
| p_out | output token rate | $1.60/Mtok |
| ℓ0 | baseline context (task + search face) | 1,200 tokens |
| g | generation length (call + first step) | 450 tokens |
| Δ_∅ / Δ_σ / Δ_F / Δ_D | context added per handoff | 0 / 350 / 700 / 1,800 tokens |
| q0 | invocation accuracy with no handoff | 55% |
| q∞ | accuracy ceiling as handoff information diverges | 92% |
| κ | information scale | 600 tokens |
| I(σ) / I(F) / I(D) | effective information load | 300 / 600 / 900 tokens |
| ρ | reconfirmation precision | 50% |
| recheck context | one-line faces of the other 4 candidates | 160 input tokens (4×40) |

## What came out

### The decomposition: every failure charged to exactly one stage

The paper's first contribution is a stage-decomposition identity.

Under completion necessity, a task completes only if the routed skill is the gold skill and its invocation is correct. End-to-end success S then reduces to S = r1·q·e.

r1 is the routing top-1 accuracy (48.9%). q(H) is invocation accuracy conditioned on correct routing under handoff policy H. e is the completion rate conditioned on correct routing and a correct invocation (declared 70%).

The accompanying gap audit decomposes the end-to-end failure rate exactly.

1 - S = (1 - r1) + r1(1 - q) + r1·q·(1 - e). The terms attribute to routing, invocation, and execution respectively.

Every missed task is charged to a single stage.

The last-mile share is r1(1 - qe) = r1(1 - q) + r1·q·(1 - e), splitting again into invocation loss and execution loss.

The recall ceiling changes what the marketing numbers mean.

S ≤ r1 ≤ rk, and the overstatement of recall-based reliability numbers is written exactly as rk - S = (rk - r1) + r1(1 - qe).

It is a ceiling, not an estimate. That is where recall numbers sit relative to end-to-end success.

In other words, in plain speech: measure whether the dish actually comes out, not whether the right recipe made the short list of 5 recipes.

Under the declared SRA nominal values, the identity does not stay abstract.

r5 = 86.7%, r1 = 48.9%, and e = 70%. At the full document handoff q = 83.7% and qe = 58.6%.

The last-mile loss r1(1 - qe) is 20.2 points.

The recall@5 ceiling exceeds end-to-end success by 58.0 points (86.7 - 28.7), exactly the sum of 37.8 points of routing headroom and 20.2 points of last mile.

The full failure decomposition reconciles to the first decimal place: routing 51.1 + invocation 7.9 + execution 12.3 = 71.3, that is 100 - 28.7 points.

The 20.2-point last-mile loss splits into invocation loss and execution loss; the exact values stay in the table.

| Failure term (full document nominal) | Value |
|---|---|
| Routing loss (1 - r1) | 51.1 |
| Invocation loss r1(1 - q) | 7.949 |
| Execution loss r1·q·(1 - e) | 12.285 |
| Total failure 1 - S | 71.3 (= 100 - 28.7) |

![Routing numbers form the ceiling of end-to-end success (qualitative)](/assets/images/posts/research/last-mile-skill-invocation/fig-ceiling.webp)
*The recall@5 ceiling (86.7%), top-1 routing accuracy (48.9%), and achievable end-to-end success (at most 28.7%) form a descending chain. Recall-based reliability numbers overstate, rather than estimate, what unattended automation actually completes. A derivation of the analytical model at declared nominal values, not a measurement.*

In other words, in plain speech: the 58.0 points between 'the right recipe is in your hand' (86.7%) and 'the dish actually comes out' (28.7%) is the ledger of picked-but-not-cooked.

### The frontier: four handoff policies close to one strictly concave curve

On the cost side, the invocation cost c_i(H) of a handoff H is linear in the context handed over.

c_i(H) = p_in·(ℓ0 + Δ_H) + p_out·g.

ℓ0 is the baseline context (task plus search face, declared 1,200 tokens) and g is the generation length (call plus first step, 450 tokens).

The declared rate card is input $0.40/Mtok and output $1.60/Mtok. Per-task cost runs 12.0 cents for ∅ and 13.4 for σ. It runs 14.8 for F and 19.2 for D.

On the quality side, a skill document carries only finitely many task-relevant instructions.

Longer documents carry boilerplate, and long contexts are used with decaying, position-dependent fidelity.

The paper models information extraction in a saturation form: q(H) = q∞ - (q∞ - q0)·exp(-I(H)/κ).

q0 = 55% and q∞ = 92%, with κ at 600 tokens.

The declared effective information loads are I(σ)=300, I(F)=600, and I(D)=900 tokens. Invocation accuracy then computes to 55.0 for ∅, 69.6 for σ, 78.4 for F, and 83.7 for D across the whole menu.

Note that I(D) < Δ_D. Roughly half of the full document is task-irrelevant at nominal values.

Two propositions close the frontier.

The first: marginal quality per marginal token cost decreases strictly along the ordered menu.

The segment slopes fall to 1039.9 for ∅→σ, 630.7 for σ→F, and 121.7 for F→D quality points per cent.

The second: under the net-benefit criterion V_λ(H) = q(H) - λ·c_i(H), the optimal policy H*(λ) closes as a threshold sequence.

As cost aversion λ rises from 0 to infinity, H* crosses D→F→σ→∅ at most once per pair.

The boundaries are λ* = 121.7 (D vs F), 630.7 (F vs σ), and 1039.9 (σ vs ∅).

An operator with moderate cost aversion lands on the σ or F side either way.

In other words, in plain speech: in most kitchens the best deal is the ingredient list alone (σ) or the list plus one photo of the finished dish (F).

The full card (D) is more accurate, but the extra accuracy costs more than it is worth.

![The cost-quality frontier of document handoff (qualitative)](/assets/images/posts/research/last-mile-skill-invocation/fig-frontier.webp)
*As handoff policies add document context, invocation accuracy rises with strictly diminishing marginal returns. Per-task cost is 12.0, 13.4, 14.8, and 19.2 cents and invocation accuracy is 55.00, 69.56, 78.39, and 83.74% across ∅, σ, F, D. The segment slopes fall to 1039.9 for ∅→σ, 630.7 for σ→F, and 121.7 for F→D quality points per cent, and the optimal policy boundaries are at λ* = 121.7, 630.7, and 1039.9. A derivation of the analytical model, not a measurement.*

| Item (full document nominal) | Value |
|---|---|
| Invocation accuracy q (∅, σ, F, D) | 55.00%, 69.56%, 78.39%, 83.74% |
| Per-task cost c_i (∅, σ, F, D) | 12.0, 13.4, 14.8, 19.2 cents |
| End-to-end success S = r1·q·e (∅, σ, F, D) | 18.83%, 23.81%, 26.83%, 28.67% |
| Segment slopes (∅→σ, σ→F, F→D) | 1039.9, 630.7, 121.7 quality points per cent |
| λ* boundaries (D vs F, F vs σ, σ vs ∅) | 121.7, 630.7, 1039.9 |

End-to-end success S = r1·q·e over the whole handoff menu comes out to 18.8, 23.8, 26.8, and 28.7%. The exact values are in the table.

The end-to-end success the handoff lives at tops out at 28.7 points (the full document arm), while the routing stage's ceiling is 86.7 points.

The 58.0-point gap is precisely the last mile.

The comparison between model tier and context also closes in closed form.

Letting the 27B teacher be tier T and the 8B student tier t, the necessary and sufficient condition for the cheaper tier with a richer handoff to beat the pricier tier with a thinner handoff is confirmed by two inequalities alone.

q_t(D) > q_T(∅) and c_t(D) < c_T(∅).

The two levers (model tier and context menu) are roughly complementary.

The handoff policy plays inside invocation what the thinking budget played between routing and execution.

### The levers: the flip condition and the reconfirmation point the next token

The flip condition settles which of invocation investment and routing investment is dominant.

c_r^pt is the per-task cost of raising routing top-1 accuracy by 1 point. c_q^pt is the per-task cost of raising invocation accuracy by 1 point (under the deployed handoff).

The necessary and sufficient condition for the invocation lever to be cost-dominant is c_r^pt/c_q^pt > q/r1, that is the ratio of the two per-point costs.

For the full document handoff at declared nominal values, q/r1 = 83.74/48.9 = 1.71.

For the router to become the cost-dominant lever, routing improvements must cost at least 1.71 times the per-point cost of invocation improvements.

Two points here.

First, the ratio moves against the last mile as routing improves.

After the reconfirmation below (declared ρ = 50%), r1 rises to 67.8% and the threshold drops to q/r1' = 1.24.

You take the cheap last-mile gains first; only then does routing investment become relatively more attractive.

Second, the condition is a statement about marginal cost per probability point.

It points exactly at the object an operator needs when deciding where the next token goes.

It is the criterion among a richer document handoff, invocation examples, a cheaper invocation model, or a routing upgrade.

In other words, in plain speech: make the recipe easier to read first, then make it easier to find.

InvocationRefine is a top-5 reconfirmation priced at the last mile.

The declared SRA gap r5 - r1 = 37.8 points. In those 37.8 points of routing the gold skill sits in the candidate set but is not committed.

At invocation time the model already holds the task context and is about to read the winner's document.

The marginal cost of showing the one-line search faces of the other four candidates is 4×40 = 160 input tokens, with no additional router call.

If the precision of confirming the committed skill or re-picking the gold skill in the correct-candidate cases is ρ, top-1 accuracy becomes r1' = r1 + (r5 - r1)·ρ.

End-to-end success rises by ΔS = q·e·(r5 - r1)·ρ.

At declared nominal values (ρ = 50%, full document handoff): r1' = 48.9 + 37.8×0.5 = 67.8%, ΔS = 11.1 points, S' = 39.7%.

The additional context cost is 64 out of 10,000 cents per task. The exact value stays in the table.

| Reconfirmation (InvocationRefine, declared nominal) | Value |
|---|---|
| Reconfirmation precision ρ | 50% |
| Additional context | 160 input tokens (4×40) |
| top-1 after reconfirmation r1' | 67.8% |
| End-to-end gain ΔS | 11.08 points |
| S' after reconfirmation | 39.74% |
| Additional context cost | 64 out of 10,000 cents ($0.000064 per task) |

Two design gates keep this lever safe.

A reselection is accepted only if the resulting call is schema-valid (a deterministic check). The reselection itself is logged.

This is so the derivation gap pathology, in which a judge accepts correct argument values less often when the reference is not visible, cannot quietly turn a correct routing into a scored miss.

This is deliberately different from the second-opinion cascade in the earlier paper.

The cascade pays a full direct-LLM routing call whenever the top-1/top-2 margin is low. The reconfirmation only adds 160 tokens to a call that is already happening.

## What to change

The deployment target of this paper is the measurement protocol itself.

For the closed forms above to be adopted, the declared constants must be re-estimable on any live registry.

This protocol is that audit and the paper's measurement counterpart.

It is designed as a 2×4×2×2 factorial, run over the frozen 63-case SRA gold set with the registry snapshot pinned at N = 2,029 (the full registry).

The first factor is the route arm: oracle versus natural.

The oracle arm commits the gold skill as top-1 so invocation is measured in isolation, the correct-routing condition.

The natural arm has the deployed router commit, so the full decomposition is scored end-to-end.

The second factor is handoff: the four policies ∅, σ, F, D.

Δ_H is re-estimated as the instrumented per-policy context delta, and I(H) is verified by fitting the saturation equation to the measured q(H) curve. The saturation form is the falsifiable hypothesis.

The third factor is the invocation tier: a tier-versus-context check between the 27B-class NVFP4 teacher and the 8B distilled student.

The fourth factor is reconfirmation: its presence or absence, estimating ρ in the natural arm.

Per-stage tokens are instrumented under the declared rate card, so every cell yields a (q, c_i, S) frontier point and a per-task cost.

Scoring is determinism-first, built on the evaluation-reliability literature.

First, schema fit. Typing and constraint checks, so an argument of the wrong type fails before it is asked of a judge.

Second, argument value accuracy. Scored with the gold reference visible in the judge input, a direct control on the derivation gap.

The gap's closure is certified by a source-shift control on a subsample.

Third, first-step consistency. Checked against the rules the skill document actually governs, so boilerplate cannot pass as conforming.

Fourth, completion. Guarded by the oracle-integrity invariant, consulting a judge only where the rule is uncertain.

There are four outputs.

The decomposition table of the gap audit, and the per-tier frontier points (q(H), c_i(H)) with the fitted saturation curve.

The flip verdict under the re-estimated constants, and ρ with the improved r1' and S'.

Since every constant is a re-estimate derived from the snapshot and the rate card, the protocol re-runs whenever the registry evolves.

The self-evolution that would age a static benchmark number is why the audit is a standing instrument rather than a one-off.

An operator's share is the direction of the next token.

The flip condition of 1.71 points where to spend it: a richer document handoff, invocation examples, or a cheaper invocation model.

At moderate cost aversion, that is σ or F.

The document becomes a productive asset with invocation-side returns.

A skill whose document is long but rich in boilerplate (a low I/Δ ratio) is expensive and low-return, a compound cost that registry hygiene alone cannot see.

ThakiCloud's share is the completed-task success decomposition of its own 2,029-skill harness.

The SRA line has been optimizing routing (recall@5 86.7%, top-1 48.9%), but whether the agent uses the routed skill correctly has never been re-checked.

This paper supplies the price of one correctly invoked skill on a self-hosted H200 GPU.

The industry's share is a price tag that blocks overstated trust.

Unattended automation has been marketed on routing/recall benchmarks that overstate achievable end-to-end reliability.

A public protocol measures the gap from picking the right skill to a real task actually completing correctly.

It prevents misallocated operator trust, and it gives any team running a skill-based agent fleet a cheap audit of post-routing loss.

Bad invocation is a safety surface too.

A wrong argument aimed at a live skill is a wrong action taken unattended, and the closest detection result shows such errors stay invisible to standard logging.

The determinism-first scoring order and the schema-validity gate on the reconfirmation are designed so that the audit itself cannot launder an unsafe invocation into a scored success.

Science's share is the first decomposition of end-to-end success in skill-based autonomous agents into routing×invocation×execution factors.

It is a decomposition equipped with a priced cost-quality frontier over invocation context policies.

It is an explicit one-step upgrade over the standardized function-calling benchmark line (call format on synthetic tools) and the SRA line (stopping at routing recall).

It moves the measurement object to document-based invocation of real skills inside a live self-evolving registry.

The saturation information model is the cost-side companion of the long-context fidelity literature, and the four-level handoff menu prices the concise-versus-verbose tool-instruction comparison as a frontier.

## What not to trust

First, the analytical character. Every number is a closed-form output over the declared nominal set, and the saturation information model (single κ scale) is a working hypothesis.

It omits the position effects and length effects recorded by the long-context fidelity literature.

Second, the 63-case gold set is small. The protocol's confidence intervals depend on it, and since the registry is self-evolving, Δ_H and I(H) drift between snapshots.

Third, the reconfirmation's ρ = 50% is a declared nominal value, not an estimate.

Since the lever's value is monotone in ρ (the refinement equation), the declared point should be read as a middle case.

Fourth: the harness is one deployment, 2,029 skills on a self-hosted H200 with 27B/8B tiers.

The identities (decomposition, ceiling) are deployment-agnostic, but the frontier's shape can differ in a registry where documents are shorter or where completing from a correct invocation is harder.

---

The paper and its accompanying materials are available on Hugging Face.

https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-15-last-mile-skill-invocation

*The body numbers are closed-form derivations over the nominal values of the declared self-hosted H200 deployment, or values attributed to the cited literature. This is an analytical paper with no new measurements. The body rounds for readability, and the exact values stay in the table and the figure captions.*
