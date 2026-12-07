---
title: "The Second Opinion: cost-quality dividends from an uncertainty-gated cascade that calls the expensive router only on hard cases"
seo_title: "The Second Opinion: agreement structure across heterogeneous routers in a 2,029-skill unattended agent harness, and the cost-quality frontier of the margin-gated cascade C(τ, g)"
seo_description: "ThakiCloud's overnight unattended agent harness routes every task to one of a 2,029-skill registry. The Second Opinion formalizes the agreement structure between two architecturally different routers, a hybrid retrieval router (BM25+embedding, RRF fusion, injection gate) and a direct LLM tool-calling router (full manifest, 27B-class self-hosted model) (fair agreement c, coincidental common error m, mutual abstention n), and prices the cost-quality frontier of a cascade where the cheap router is the default and escalation to the expensive LLM arm happens only when the margin M falls below the gate τ or the injection gate fails. Under the declared self-hosted H200 premise (input $0.60/Mtok, output $1.20/Mtok, prefix cache sensitivity φ_c ∈ {0, 0.5, 0.9}), the vertex τ=0.7 delivers a composite accuracy of 0.908, 8.6 points above always-retrieval 0.822 and 19.6 points above always-LLM 0.712, at $0.0114 per task, 25% of always-LLM ($0.0462). The quality-neutral band extends to an escalation share of 57.6%, or a margin gate τ ≲ 2.7. The margin-density corollary shows the expected top-1/top-2 margin shrinks as 1/d with the name-prefix family size d, so a 10-member family cuts the expected margin to 1/9 of a 2-member pair. The stream-wide agreement rate is about 0.632 under the declared masses, and the disagreement log is repurposed as a registry health signal that localizes twin-skill duplication in the low-margin dead zone. An 18-arm preregistered sweep and falsification conditions F1-F5 on a 63 gold-label audit bench and 163 days of 46,018 live routing logs target every premise. All frontier values are model-derived on the declared premise; this is an analysis paper with no new measurements."
excerpt: "Medicine does not order a second opinion for every patient. It orders one for hard cases only, and its value comes from the errors being uncorrelated, from an independent methodology. ThakiCloud's 2,029-skill unattended agent harness also runs two architecturally different routers in parallel, and The Second Opinion prices when to call the expensive one. A cascade where cheap hybrid retrieval is the default and only the ambiguous tail that opens the margin gate is handed to the direct LLM arm delivers a composite accuracy of 0.908 at the vertex (τ=0.7), 8.6 points above always-retrieval and 19.6 points above always-LLM at 25% of always-LLM cost. The quality-neutral band extends to τ ≲ 2.7, and the disagreement logs of the two routers become a registry health signal that localizes twin-skill duplication. Every number is model-derived on the declared self-hosted H200 premise, and the 18-arm preregistered sweep and five falsification conditions are the path to confirmation or refutation."
date: 2026-12-08
tags:
  - router-cascade
  - hybrid-skill-routing
  - direct-llm-tool-calling
  - uncertainty-gated-escalation
  - router-agreement
  - cost-quality-frontier
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/second-opinion-router-cascade/"
categories: [research]
author_profile: true
toc: true
---
This is a post for Korean cloud and AI engineers who run an unattended agent harness over a 2,029-skill registry on a self-hosted H200 overnight, or who own the token spend of that routing layer. In one line: the new paper from ThakiCloud's research team, The Second Opinion, prices the policy where the cheap retrieval router is the default and the expensive LLM router is called only on requests whose uncertainty has grown. Under the declared self-hosted H200 serving premise, this cascade delivers a composite accuracy of 0.908 at its vertex (margin gate τ=0.7), 8.6 points above always-retrieval (0.822) and 19.6 points above always-LLM (0.712), at only 25% of the always-LLM cost. The paper also formalizes the agreement structure of the two heterogeneous routers themselves and proposes using that agreement and disagreement as an audit signal for registry health.

One thing before you read on. Every frontier number in this paper is model-derived on the declared nominal premises, not a value backed by new measurements. The procedure for confirming or falsifying these predictions with measurements is a preregistered protocol of an 18-arm cascade sweep and five falsification conditions, and the limitations section maps that terrain.

## Problem: 'which arm is right' had an answer; 'when to call the expensive arm' did not

In an unattended agent harness, every incoming task is routed to one entry in the skill registry. The evaluation registry of the ThakiCloud harness is frozen at 2,029 entries, and each entry consists of a name, a description capped at 240 characters, and a kind. Two architecturally different routers sit over this registry, both engaged on every task.

Router A is hybrid retrieval. It fuses the two rankings of BM25 and dense embeddings (EmbeddingGemma-300M, 512 dimensions) with RRF (reciprocal rank fusion, k=60). A skill is injected only when the top-1 fused score clears the harness injection gate of 6.0; if it does not, the task runs without a skill. With one local embedding forward pass per task plus CPU-side lexical retrieval, around 200 tokens equivalent, it is the cheap side.

Router B is direct LLM tool calling. It puts the full manifest, the names and 240-character-capped descriptions of all 2,029 skills, into the prompt. Model-derived input tokens are about 142K. The self-hosted 27B-class model is made to emit a single select_skill tool call over the whole registry. A choice that is invalid or not in the registry falls through to None. It costs at least two orders of magnitude more than A.

But the question of which arm is right already has an answer. Prior ThakiCloud work derived the cost crossover and the quality crossover at which direct selection loses to hybrid retrieval at roughly 32 and roughly 300, respectively (nominal values). A 2,029-entry registry is far past that threshold. A being the default router is settled. The open question is on the 'when' side. How much the two routers agree on the same task stream, and whether the structure of that agreement and disagreement carries information that can move a decision, is the first question. Which payment rule makes B function as a second opinion rather than the default is the second.

Medicine has the same structure. It does not order a second opinion for every patient but for hard cases, and its value comes from the errors of an independent methodology being uncorrelated with the primary diagnosis. Other systems also gate on confidence, but they do it with a learned confidence scalar between two instances of the same architecture. Before this paper, nobody had measured the agreement structure between two decision pipelines of different architectures.

## Design: C(τ, g), which calls the expensive router only when the cheap router's uncertainty grows

The cascade policy C(τ, g) is simple. Run A on every task, and call B only when A's top-1/top-2 fused score margin M is below the gate τ or fails to clear the injection gate of 6.0. The rest of the tasks take A's decision as is. The share of tasks that call B, the escalation share ρ, is computed as the gate-failure share γ_g (declared 0.08) with the margin distribution added on: ρ(τ) = γ_g + (1-γ_g)·F_M(τ).

![Structure of the uncertainty-gated cascade policy C(τ, g)](/assets/images/posts/research/second-opinion-router-cascade/fig1-cascade-flow.webp)
*The cheap hybrid retrieval router runs on every task, and the expensive direct LLM router is called only when the margin is low or the gate fails. The decision log from running both arms together becomes an auditable registry health signal. A conceptual diagram of the cascade policy; it carries no quantitative claims.*

The agreement structure of the two routers is formalized in three cells, taken over positive tasks with gold answers. c is fair agreement: both pick the right one. m is coincidental common error: both pick the same wrong one, with the typical case being twin skills that share a name prefix picked together. n is mutual abstention: both return None. The decomposition identity is Pr(a ≠ b) = 1 - c - m - n, which says disagreement is the base event and agreement is the event that must be explained. The core condition of the paper is the second-opinion inequality. The necessary and sufficient condition for common agreement to be a confirmation signal (posterior of 1/2 or above) is c ≥ m: true fair agreement must outpace coincidental common error. If the two routers fail on the same twins (shared embedding family, shared vocabulary), m sticks to c and the agreement becomes noise. If the error regions are uncorrelated, m ≪ c and agreement becomes information. With the declared tail (low-margin task block) values, the probability that A's choice is right on a tail task rises from a prior of 0.40 to 0.85 on agreement, and the probability that A is wrong reaches about 0.81 on disagreement. The asymmetry in which both directions carry information is what makes the escalation decision worth creating. Under the declared agreement masses, the stream-wide agreement rate is about 0.632.

There is also a corollary linking margin and registry density. If d close twin skills compete at the top of A's fused ranking, the expected top-1/top-2 margin shrinks inversely with the family size d. A 10-member family cuts the expected margin to 1/9 of a 2-member pair. Dense name-prefix families concentrate where the gate fires, and sparse families where it does not. Registry density becomes the first-order driver of low-margin tasks. As new twins get admitted and the registry evolves by itself, the low-margin share rises, and the cascade automatically pays the price of a second opinion where things have become ambiguous. That is why the agreement log becomes a standing health monitor.

## Results: at the vertex it beats both static arms, and the vertex is no knife-edge

The margin gate orders tasks by ambiguity. Lower the gate and escalate from the lowest-margin tasks first, and the ambiguity tail is caught first. In the declared block structure, A is strong on the head (high margin, about 75% of the stream) and weak on the tail (low margin, about 25%), and B is the opposite.

![Head/tail block accuracy of the two routers: complementary error regions](/assets/images/posts/research/second-opinion-router-cascade/fig3-block-accuracies.webp)
*Router A is strong on the high-margin head block (declared accuracy 0.96); Router B is comparatively strong on the low-margin tail block (declared accuracy 0.75). The two routers' non-overlapping error regions make the cascade dividend possible. A result of the analysis model, not a measurement.*

The quality function is a tent. It starts at the always-A level (0.822), climbs at a slope of +0.35 as the tail is escalated, and hits the vertex of 0.908 at the tail boundary (escalation share 24.6%, τ*=0.7). After that, as head tasks B is weak on start being handed over, it descends at a slope of -0.26 and lands back at the always-B level (0.712). Cost is linear in the escalation share, so at the vertex the policy is Pareto-superior to both static arms at once. Cost per task is $0.0114, 25% of always-LLM's $0.0462.

![The quality tent of the uncertainty-gated cascade (schematic)](/assets/images/posts/research/second-opinion-router-cascade/fig2-quality-tent.webp)
*The shape of the model-derived frontier. Composite accuracy starts at the always-retrieval level (0.822), rises as the margin gate escalates the ambiguous tail, hits the vertex of 0.908 above both static arms at the tail boundary (about a quarter of the stream, τ*=0.7), and comes back down to the always-LLM level (0.712). An analysis model, not a measurement.*

The vertex is no knife-edge. The quality-neutral band, that is, the region where always-retrieval quality is not lost, extends to an escalation share of 57.6%, or τ ≲ 2.7 in margin-gate terms. Wherever in the band the gate is placed, quality does not fall below always-retrieval. It is a policy with no quality risk from retuning τ after deployment.

Prefix-cache sensitivity is declared as φ_c ∈ {0, 0.5, 0.9}, and B's cost per task is $0.0867, $0.0462, and $0.0138 respectively. If there were no prefix cache at all (φ_c = 0), every dollar value would rise by a factor of 1.88, but the quality values and all orderings stay the same. Because the A/B cost ratio is fixed by architecture, the structure of the dividend does not depend on the rate card.

## Implications: company, society, science

The company gets a measurable policy that decides when to pay for the expensive routing step in its overnight unattended agent loop. Running C(τ, g) turns the two routers' agreement and disagreement rates into new metrics of registry health. A persistent low-margin dead-zone disagreement points at the names where twin-skill duplication sits, effectively directing a merge or a rename. It is also a standing monitor that complements the validation tests which block twins at introduction: it tracks twins that slipped in before admission and twins born from quiet edits.

For society, per-task routing token spend and energy of autonomous agent fleets shrink without quality loss. Self-hosted unattended automation opens up economically even to small teams, and the agreement/disagreement log turns the routing decisions made during autonomous operation into an auditable transparency signal.

For science, this is the first formalization of the agreement structure between heterogeneous routing architectures, between the retrieval-based and the parameterized direct selection. The decomposition identity, the agreement-possibility condition, the margin-density corollary, and the cascade superiority and band proposal close off the shape of the cost-quality frontier. It is also an explicit upgrade of static single routers (the RouteLLM family): the gate moves from a learned scalar between two instances of the same architecture to a structural score statistic between two arms of different architectures (the margin of the cheap arm). The policy becomes a family an 18-arm sweep can walk, and the decision log itself becomes auditable telemetry.

## Limitations: every number is model-derived on declared premises, and the margin is not a calibration

Every frontier value, agreement rate, and posterior in this paper is a value computed from declared parameters. The road to confirmation or refutation is the preregistered 18-arm sweep. The arms are τ ∈ {0, 0.5, 1, 1.5, 2, 3, 4, 6, 99} with g ∈ {T, F}. It runs on a fixed 63-item gold-label audit bench and on 163 days, 46,018 live routing log entries. The falsification conditions F1-F5 target the premises one at a time. F3 is the case where the measured tail gap (B's tail accuracy minus A's tail accuracy) is 0 or below; if that breaks, the quality dividend itself disappears. The lucky part is that the practical claim surviving in that case (using the agreement structure as a health monitor) does not depend on the dividend.

The margin M is a structural score statistic, not a calibrated probability. In the recent confidence audits cited by the paper, triage models often turn out to be confident yet uncalibrated. A learned gate layer is declared as follow-up work, and this paper's structural gate is its zero-shot baseline. The registry is a static snapshot frozen at 2,029, while a live registry keeps growing and the margin distribution drifts. The health signals above exist to track that drift. B arm's behavior on invalid calls can flip under prompt changes, and F4 keeps watch at that end. B's prompt is frozen. The cost computation is limited to self-hosted H200; switching to a hosted API rate card changes the dollars but not the structure, because the A/B cost ratio is fixed by architecture.

---

The paper and its accompanying materials are available on Hugging Face.

https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-08-second-opinion-router-cascade

*The numbers in this post are model-derived on the nominal premises of the declared self-hosted H200 deployment, or values attributed to cited references. It is an analysis paper with no new measurements. The procedure that turns these predictions into measurements (the 18-arm sweep and the five falsification conditions) is in the paper.*
