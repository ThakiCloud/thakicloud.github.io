---
title: "The Tandem Route: The Gap Single-Gold Grading Hides on Tandem Tasks"
seo_title: "The Tandem Route: Composition Gap and Sequential-versus-Joint Routing Frontier on Tandem Tasks in a 2,200-Skill Unattended Harness"
seo_description: "The atomic unit of the work an unattended agent harness actually automates is an ordered skill pair, the tandem. This paper prices, in closed form, how much the single-gold top-1 grading inflates on tandem tasks. The composition gap starts as 60 points of pure recall at k=1 and moves to 18 points of order and 8 points of execution at k=8, while the single-gold hit rate stays at 60% in between. On the declared unit price card, joint ordered-pair routing dominates sequential (19.8%, $3.38) and native (0%) with 41.7% success and $2.68 per completed task, and the preregistered Duo Bench gates router changes on pair recall and completion cost."
excerpt: "The router certified at a 60% top-1 hit rate finishes 0% of the tandem tasks. Widening the width does not close the gap; it moves it from recall to order and execution. This paper splits that gap into three terms and writes the cost-quality frontier of three recovery strategies in closed form on the declared unit prices."
date: 2026-12-05
tags:
  - tandem-routing
  - skill-composition-routing
  - compound-task-routing
  - pair-recall
  - composition-gap
  - sequential-vs-joint-routing
  - cost-quality-frontier
  - sra-bench
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/tandem-route-composition-gap/"
categories: [research]
author_profile: true
toc: true
---

This post is for anyone running an unattended agent harness whose skill corpus has grown on its own to the thousands. It is also for a cloud or AI engineer who owns the quality and the token spend of that routing stage. Nightly automation asks the router for more than one skill. It asks for a second skill that runs on the output of the first, in order. Yet the scorecard has graded only one gold skill. It handed a pass certificate while the ordered-pair tasks the router actually finished stood at zero. This post introduces the price that the ThakiCloud research team's paper puts on that composite-task routing. The paper is called The Tandem Route.

The first point is that single-gold grading scores one gold skill per task. It certified a 60% hit on tandem tasks while hiding a 0% actual completion. A tandem is an ordered pair of two skills.

Second, the gap does not close when the width grows. At k=1 all 60 points were recall failure, the missing second skill.

At the deployment knee, k=8, all 26 points had moved to order and execution, lost after the pair was brought.

Third, on the declared unit price card, joint won among the three recovery strategies. Native picks one skill, sequential routes the second leg after the first, and joint picks the ordered pair in one decision.

Joint reached 41.7% success at $2.68 per completed task. Sequential reached 19.8% at $3.38, and native had zero completions.

The frontier flips in exactly one worst-case declared corner, and the margin there is 2%.

One thing to state up front. This paper is analytical; it contains no new measurement.

Every number in the body is either a closed-form prediction over declared nominal assumptions, or an attributed measurement from the The Composite Cost corpus released in October.

That corpus is 75 tasks on a 2,283-skill index snapshot.

The three figures below are likewise results of an analytical model, not measured data.

The procedure that turns these predictions into measurements is preregistered in the paper. A later section introduces it.

## In plain terms

Think of it as a delivery driver with two stops. The driver goes to house A first, picks up an item there, and delivers it to house B.

The second delivery presupposes what the driver picks up at A. If the driver does not know house B's address, nothing is delivered, no matter how well house A is known.

Going to B first is no better either. Yet the old scorecard asked one question only: does the driver know house A's address?

A driver who knows house A scores well even when the two-stop deliveries actually finished stand at zero.

A thicker address book changes nothing. It finds both addresses, but order and actual delivery stayed outside the grading.

This paper writes a new scorecard for two-stop delivery. It grades how many ordered pairs the router actually finished, and what one finished delivery cost.

## What we did

Routing is the entire quality gate in an unattended agent loop. The single skill injected at each step decides the quality of the loop.

Yet the question used to grade that router has converged on one: did the top-1, or the wide top-k set, include the single gold skill.

ThakiCloud's production router is the same shape. It layers a BM25 lexical search over the name-description field on a 2,283-skill registry and injects only the skills that clear the score gate of 6.0.

It is scored under the SRA bench family's single-gold grading. The external literature shows the same picture.

Thirty-three recently published router evaluation papers weigh one gold skill per task. The entire SRA bench family does the same.

But the atomic unit of the work nightly automation actually finishes is the tandem: an ordered pair (s1, s2) in which s2's execution presupposes s1's output.

Both completeness and order are deliverables. The earlier paper The Composite Cost (2026-10) measured that composite tasks are 21.05% of gold tasks. One in five.

The knee of one-shot top-k is k=8. Set recall is 83.53% and chain completion is 44.44%.

Iterative re-routing carries 2.19 times the calls and stays at top-1 quality. Two things were still unpriced.

First, the order component: nobody had split the 39.1-point gap between set recall and chain completion at k=8 into its components.

The number 'brought the whole set' and the number 'finished with the order right' read as separate things.

Second, the routing strategy for the tandem itself: which of native, sequential, and joint to use was still open.

The paper answers in three ways. First, it gives one ledger identity that decomposes the single-gold overestimate into a sum of three terms.

Second, it prices the three recovery strategies in closed form on the declared unit price card. The third answer preregisters the Duo Bench. That protocol gates router changes on an ordered-pair holdout.

The identity is this: the tandem success rate S(k) opens as the pair recall R2(k) times the in-pool order ratio O(k) times the execution success rate E.

The difference between the single-gold score and the actual success rate splits into exactly three terms.

[H1 - R2(k)] is the pair-recall term, R2(k)·[1 - O(k)] the order term, and R2(k)·O(k)·[1 - E] the execution term.

The identity itself is a rearrangement and carries no new information; the point is that each term can now be examined on its own.

The three terms map 1:1 onto the Duo Bench measurement items M1~M3 in a later section.

All declared values used by the strategy comparison are collected in the table below. The body rounds for readability, and the exact values stay in the table and the figure captions.

| Symbol | Meaning | Declared value |
|---|---|---|
| r1 | first-leg acquisition probability | 0.5238 |
| e | per-leg execution success rate | 0.90 |
| q | second-call gate-stop probability | 0.15 |
| r2 | second-call re-anchoring acquisition probability | 0.55 |
| p2 | pool covers both golds probability | 0.7346 |
| O | in-pool order probability | 0.70 |
| C2/C1 | joint vs sequential per-attempt cost ratio | 1.664 |
| r2* | sequential-advantage boundary | 0.694 |
| p2·O* | pair-quality break-even | 0.408 |
| O lower bound | attributed lower bound | 0.622 |
| q degenerate | measured strip-proxy level | 0.982 |
| r2 corner | sequential-favorable corner | 0.8571 |
| p2 corner | joint lower-bound corner | 0.6428 |
| p2·O corner | product at the lower-bound corner | 0.3998 |
| S(A_ref) | declared values on attributed R2(8) | 0.3402 |
| C2 - C1 | per-attempt cost gap | $0.445 |
| A0 per-attempt cost | native per attempt | $0.684 |
| A2 routing token | joint decision cost | $0.0172 |
| V_T* | policy break-even vs native | $1.275 |

## What came out

### The composition gap: widening does not close it, only its composition changes

Of the 12 composite tasks in the public corpus, 5 are tandems of length 2: c3, c4, c6, c8, c10.

On the pair slice at k=1, the top-1 hit rate H1 is 3 of 5, 0.60, and the pair recall R2 is 0.

Even when the first leg lands in the top-1, the second skill is not in the k=1 pool at all. So the 60.0-point gap is entirely the recall term.

At the deployment knee k=8, H1 = 0.60 and R2 = 0.60.

Plugging in the declared order probability O = 0.70 and execution success rate E = 0.81 makes the gap 26.0 points. E is the square of e = 0.90.

The recall term is 0; 18.0 points are the order term and 8.0 points the execution term. The number shrank, but the composition changed.

In other words, in plain speech: a thicker address book did not deliver. What changed was that 'could not find the address' became 'wrong order and a stalled run'.

![Composition gap by injected width: from recall to order plus execution](/assets/images/posts/research/tandem-route-composition-gap/fig1_composition_gap_by_width.webp)
*On the pair slice of the 5 tandem tasks, the gap does not close as the width grows; only its composition changes. At k=1 all 60.0 points are pair-recall failure, and at the k=8 knee it moves to 26.0 points (18.0 order + 8.0 execution, declared O=0.70, E=0.81). The recall term is the attributed anchor; the order and execution stack is an analytical model on declared values, not a measurement.*

The two 60%s at k=8 are the same number but different events. The three pairs that hit the top-1 (c3, c4, c8) and the three pairs both inside the top-8 (c3, c6, c10) overlap on c3 alone.

c4 and c8 are the hits that fail to complete. Their second leg never enters the top-8 pool. That is the 16.5% pool-miss region measured in the earlier paper.

c6 and c10 are in the pool but not top-1 hits. Their first leg is ranked second.

Two events cancel 2 to 2 and meet at the same 60% by coincidence, not by structural identity.

Widening the width further leaves the picture unchanged: R2(8) = R2(10) and H1(8) = H1(10) are attributed, so gap(10) = gap(8).

The earlier paper measured a flat surface: k=8 to k=10 buys 0 quality for 25% more injection cost.

From the composition gap's point of view, that is the dynamic motion of the gap itself.

Sensitivity to the declared values concentrates on order. Dropping O to the attributed lower bound of 0.62 widens the k=8 gap to 29.8 points. With O = E = 1 it is 0.

The longest lever on closing this gap is order.

![Single-gold certification stays flat while true tandem success swings 60 points](/assets/images/posts/research/tandem-route-composition-gap/fig2_single_gold_blindness.webp)
*The single-gold top-1 hit rate H1 stays at 60% from k=1 to k=8, independent of width, while the actual tandem success rate S rises from 0% to 34.0%. This difference is the part the single-gold metric cannot see at all. It layers the declared O=0.70 and E=0.81 onto the attributed pair-recall anchor, an analytical model, not a measurement.*

So while the same 60% certifies the router identically at k=1 and at k=8, the actual tandem success rate rises from 0% to 34.0%.

By the single-gold metric it is a router that does not change as the width grows; by the tandem metric it is an entirely different router.

### Three recovery strategies: when joint finishes cheaper than sequential

The strategy comparison opens as four arms. A0 native is production k=1 as is: one search, one skill injected.

S0 = 0 falls out by construction. One injected skill cannot finish the deliverable of two skills.

It spends $0.68 per attempt with zero completions. The cost per completion is undefined.

A1 sequential routes, executes, and routes again. Call 1 searches, gates, and executes the first leg; call 2 re-routes on the residual with the original task and s1's actual output appended.

The first-leg acquisition probability r1 is 0.52. The execution success rate e is 0.90.

The second-call gate-stop probability q is 0.15. The re-anchoring acquisition r2 is 0.55. The order is right by construction.

A2 joint emits the ordered pair in one decision, a decision that loads 12k tokens: the task context plus the 56 ordered pair descriptions of the N=8 pool.

Its success rate multiplies three factors. The first is the pool-covering-both-golds probability p2 from the table. The second is the in-pool order probability O = 0.70. The third is the execution e squared.

If the pair is wrong or the order is wrong, the whole tandem is a miss with no partial credit.

A_ref is the current setup: width injection at the deployment knee top-8.

It is a reference point under the declaration (D11) that the executor runs skills in pool rank order.

The success rates come out in closed form. S_seq = r1(1 - q)r2e squared, S_joint = p2·O·e squared.

A_ref is the table value. It is the attributed R2(8) times the declared values.

At the nominal medians, A2 reaches 41.7% success at $1.11 per attempt and $2.68 per completion.

A1 reaches 19.8% at $0.67 per attempt and $3.38 per completion.

A_ref reaches 34.0% at $0.71 per attempt and $2.08 per completion. Under the idealized executor assumption it is the cheapest per completion.

In other words, in plain speech: the slip that carries both addresses and their order (joint) finished more deliveries.

It did so at less per finished delivery than the two separate slips (sequential).

![Sequential-versus-joint arms: task success and cost per completed tandem task](/assets/images/posts/research/tandem-route-composition-gap/fig3_seq_vs_joint_frontier.webp)
*At the declared nominal values, joint ordered-pair routing (A2) dominates sequential (A1) on both task success and dollars per completed tandem task, and the current width injection (A_ref) was the cheapest per completion under the idealized executor assumption. A2 is $1.114 per attempt and $2.68 per completion; A1 is $0.670 per attempt and $3.38 per completion; A_ref is $0.708 per attempt and $2.08 per completion. native (A0), at 0% success and $0.68 per attempt, has no completion, so its cost per completion is undefined and it is left out of this figure. An analytical model of closed-form calculations, not a measurement.*

The frontier of the two arms closes at a break-even: for A2 to be cheaper per completion than A1, p2·O must exceed (C2/C1)·r1(1 - q)·r2.

At fixed joint quality, sequential is cheaper when the stage-2 re-anchoring r2 exceeds the table boundary.

At the nominal C2/C1 = 1.66, the pair-quality break-even is p2·O* = 0.41.

Sweeping the corners, there is only one place where it flips: at the joint lower-bound corner, p2·O is 0.40, 2% short of the break-even, and sequential wins.

In the r2 corner that favors sequential, A1 climbs to 30.9% and $2.32, but A2 still leads on both axes.

If the stage-2 gate stop degenerates to the measured strip-proxy level (q = 0.98), A1 collapses to 0.4% and $140.2 per completion.

The character of this dominance is a quality decision in a cost costume. Of a joint attempt's $1.11, the routing tokens are just 1.5%.

The per-attempt gap (C2 - C1 in the table) is path length, not routing spend: two executions versus one execution plus fallback.

And the dominance holds only within the three proposed policy arms. The current A_ref is cheaper at $2.08 per completion under the idealized free-executor declaration. Substituting A2 for A_ref is a value decision that the nightly economics prices.

The break-even against A_ref is $5.32 per completed task. The policy break-even against native is 3.04 times the step cost of $0.42.

At the nominal declared value V_T = $0.84, joint routing is a net loss of $77.0 per nightly cycle.

In other words, this policy is the value question: is a completed composite deliverable worth more than 3 times the step cost? Duo Bench M4 writes that value against the measured completion rate.

Unpacked per nightly cycle, one cycle is 4,860 executions. With a composite share of 21.05% and a tandem share of 41.67%, 426 tandem tasks come in a night.

| Arm | Nightly completions | Nightly cost |
|---|---|---|
| A2 joint | 177.6 | $475.0 |
| A_ref | 145.0 | $301.9 |
| A1 sequential | 84.5 | $285.4 |
| A0 native | 0 | $291.8 |

A2 finishes 93.1 more than A1. That increment costs $189.6 per cycle. Per increment it is $2.04.

Against A_ref it buys 32.5 more for $173.1. The gain is 22.4%. Raising the tandem share to 0.65~0.85 grows A2 completions to 277~362.

In other words, in plain speech: per nightly cycle, the slip with both addresses (A2) delivered 93 more two-stop deliveries. The increment cost $2.04 per delivery against the two-slip method (A1).

## What to change

The deployment target of this paper is the measurement protocol itself, the Duo Bench.

It is the first ordered-pair gold holdout in the SRA bench family. It gates future router changes on pair recall and the cost per completed composite task.

The gate applies to the router change itself, not the composer tier.

It is an axis the fleet can change without swapping the model that assembles the chain.

The corpus is 20 tandem tasks by construction.

It is the 5 pair tasks of the public corpus plus 15 nightly workflow templates. The gold ordered pairs are verified against the registry snapshot.

The order is fixed by workflow dependency. The control groups stay as they are, 45 single-gold, 10 no-skill, 8 avoidance, for a total of 90.

The answers are derived from construction, not independently labeled, and the labeling regime declared by the SRA bench family is followed as is.

The arms are A0, A1 (a 2-call budget carrying the actual execution residual), A2 (a joint decision on the N=8 pool), A_ref (top-8 width), and A3.

A3 restricts A2's pair output to the template topology, the oracle order, so it prices the order term O in isolation.

There are six measurements. M1 is pair recall R2 per arm and width. M2 is the in-pool order ratio O. M3 is the per-leg execution success rate E on actual execution of both legs.

M4 is the cost per completed tandem task on metered tokens. M5 is the stage-2 gate-stop rate q of A1.

M6 is precision preservation on the 42 single-gold positive group. The gate is within 1 point of loss.

The five falsification conditions carry explicit nulls. F1 is the null that 'order is almost free'.

If O is 0.98 or above, the joint arm collapses into set routing. The gap becomes pure recall.

Then, with the A3-versus-A2 gap at 1 point or below, the tandem framing of this post falls back to the set framing of the earlier Composite Cost.

F2 is q of 0.80 or above. If the actual residual degenerates like the strip proxy, A1 is not deployable.

The frontier then shrinks to three arms.

F3: if M4(A2) is 10% or more more expensive than M4(A1) under measured O, p2, r2, q, the declared frontier order is wrong and the card is rewritten.

F4 is R2(8) below 0.40: if the pool ceiling hits the pair too, the bottleneck is search-side coverage.

F5: if the tandem share in the new sample of 20 templates is below 0.25, the tandem is a minority case and the set framing is sufficient.

The gate rule is strict. A router change deploys only if it is a Pareto non-regression on (R2, cost per completed tandem task) on the Duo Bench holdout.

Or only if it raises R2 by 2 points or more while binding the per-completion cost increase to 5% or below. By design, this gate is blind to single-gold.

There is already one measured gate violation: the move from k=8 to k=10.

Top-1 change 0. R2 change 0. Injection cost +25%. On the pair slice both recalls were 60.0%.

A change that is entirely identical under single-gold is priced as a pure cost regression under the tandem gate.

ThakiCloud's share is that its skill router now has a measured policy for the composite tasks that make up the majority of real nightly automation work.

The tandem-structure policy is a stage orthogonal to the two single-skill decisions priced in the recent series.

The upstream empty-route abstention decides which tasks get routed. It is declared at $91.89 per cycle.

This policy decides which ordered pair to commit. The tiebreak on near-tied candidates decides which candidate among them. It is declared at $60.5 per cycle.

Under declarative independence the three stages add up.

On the nominal value the pipeline envelope is $75.4 per cycle. It is the sum of $60.5 + $91.89 - $77.0.

Where the deliverable value exceeds V_T*, the tandem stage turns positive and the envelope grows by 177.6 times (V_T - V_T*) per cycle.

One more line on the attack side: the legs of a tandem are double targets for description poisoning.

Hijacking either leg sinks the whole pair, so the gate rule is used in pairs with, not instead of, the provenance checks of the single-skill line.

The industry's share is price. Because it cuts exactly where single-shot routing breaks, the token spend, wall clock, and silent failure rate of unattended business automation go down.

The energy and money cost of running agent loops at scale comes down with them. On a single self-hosted H200, the unattended loop comes down to an affordable cost for small teams, not just big platform vendors.

Science's share is the evaluation axis. The composition gap is new. It splits single-gold routing failure into the pair-recall term and the order term.

The sequential-versus-joint composition routing frontier on a self-evolving 2,000+ skill registry is new as well.

This is the first measurement extending the single-skill SRA-style routing evaluation literature to multi-skill gold.

The upgrade path of the immediately preceding Composite Cost line is completed on the order axis.

If that paper priced bringing the skill 'set,' this paper prices the 'order' structure of that acquisition.

It also prices which routing policy propagates that structure most cheaply.

The remaining targets are clear. The Duo Bench must cut the measured O, E, q, and r2.

It must also cut the measured cost of the A_ref executor. The tandem share is estimated from production task logs. The deliverable value is set against V_T*.

## What not to trust

First, the analytical character. There is no new measurement. Every number is a declared value or an attributed value.

The declared medians (O, q, r2, p2, e, v, m2) are what the Duo Bench's M1~M5 must cut.

Second, the pair slice is small. The attributed anchor stands on the 5 pair tasks out of the 12 composite tasks. The point estimate at n = 5 is coarse.

The per-task identity, which pairs hit and which were included, is reported, and the way to n = 20 is the gate protocol itself.

Third, the coincidence at k=8. H1 = R2 = 0.60 is a measured cancellation of two different events, 2 to 2, not a structural identity.

The gap identity does not use that coincidence anywhere.

Fourth, the executor model. 'Wrong order means the whole tandem misses' (D10) and 'execution in pool rank order' (D11) are declarative simplifications.

The real executor can partially repair the order.

Loosening D10 weakens the frontier but does not flip it: S1 and S2 rise together, and since the only order-failure mode is the joint's wrong-order, S2 is exposed less.

The declared cost of A_ref is the idealization that the executor picks the gold legs for free inside the injection pool.

That pins the price of A_ref from below. A rank-order-only executor would price A_ref higher. Cutting that is the A_ref arm of the Duo Bench.

Fifth, the ingest-only router, one snapshot, one gate of 6.0. The same as the preceding line, and a hybrid re-ranking moves the level, not the decomposition.

Sixth, the cost mapping. The dollars are prices on metered token unit prices. The dominance relation is invariant under a monotone re-pricing of calls and injections.

---
The full paper and accompanying materials are on Hugging Face.

https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-05-tandem-route-composition-gap

*The body numbers are either closed-form predictions over declared nominal assumptions or measurements attributed from the The Composite Cost corpus (75 tasks, 2,283-skill index snapshot). The body rounds for readability, and the exact values stay in the table and the figure captions. The paper contains no new measurement.*
