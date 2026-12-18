---
title: "Deploy Fear Is Not About Bugs: Why You Should Split Deploying From Releasing"
excerpt: "If you finish a feature, pass every test, and still lose sleep the night before shipping, the fear is probably not about the code. It is about the change reaching every user at the same instant. This post argues for separating deploy from release, then builds that separation out of a single decision point in your code."
seo_title: "Separate Deploy From Release: How to Control Blast Radius"
seo_description: "Afraid to ship to production? The problem is usually exposure, not bugs. Learn why deploy and release are different events, how to default flags safely, what flags cannot protect you from, and how to measure rollback time."
date: 2026-12-19
last_modified_at: 2026-12-19
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - feature-flags
  - progressive-delivery
  - release-management
  - deployment-strategy
  - sre
  - engineering-practice
  - canary-releases
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-feature-flag-discipline/"
ebook: /assets/ebooks/the-feature-flag-discipline.pdf
ebook_title: "The Feature Flag Discipline"
ebook_pages: 36
---

If you write code for a living and still feel a knot in your stomach when you push to production, you are not unusually anxious. You are working inside a setup that turns deploy day into a single all-or-nothing event. What you take away from this post is not another checklist of tests. It is one structural change, the ability to decide in advance how many people a change is allowed to touch.

The claim is simple. Production fear is not caused by bugs. It is caused by bugs meeting every user at the same moment. Once you separate the instant code reaches your servers from the instant code reaches your users, failure stops being a disaster and becomes a number you can read.

The rest builds that separation out of one decision point in code, plus the rules that keep it honest. Those rules cover what the default should be when the flag system cannot answer, what a flag will not protect you from, and how to prove rollback works instead of merely hoping it does.

## The fear is narrower than you think

When a feature is finished, the worries that surface at night are usually the same four. Will the data get corrupted? Will performance drop? Can we roll back? What if a user notices? Walk through them in order and the answer is unexpectedly simple.

The first two are already handled. You ran the code locally, the tests pass, and when something does break the error message is specific enough to search for. If you genuinely believe your data will be corrupted, that is a verification problem rather than a shipping problem. No amount of release machinery rescues a function you never exercised.

The last two are the ones that actually cost you sleep, and they are the ones that have nothing to do with code quality. The fear is about the change being exposed to everybody at once. A beautifully written change that reaches everyone simultaneously makes everyone your test audience.

So the unit of fear is not the probability that a bug exists. It is the number of people reached before that bug gets found. Your response changes direction. Instead of pouring effort into finding the bug, you spend effort capping how many people it can reach.

This matters more if you work alone, not less. With a reviewer on the team, somebody else reads your code and catches what you skim past. Alone, that job is yours, and tired people are bad at it. The closer you are to code, the less you suspect your own assumptions. A flag is a cheap way to leave tomorrow's version of yourself an option.

One counterexample deserves naming. Splitting deploy from release is not always correct. Security fixes, say a session hijack patch or a payment forgery hole, get more dangerous every day you delay them. For those, full exposure is the safer choice. Gating trades a small risk for a large one. The rule is therefore not always split, but split by default with exceptions written down. An exception you did not write down is not an exception. It is a rationalization.

## Deploy and release are two different events

A deploy is the event where code reaches your production servers. A release is the event where that code reaches a user's hands. Read side by side, the difference is obvious. Teams that use the two words as synonyms end up scheduling them for the same minute.

Vocabulary shapes structure here. If one word covers both events, then every act of pushing code carries the full risk of a release, because you have no word for a push that carries none. So teams defer pushing and invest instead in making the push itself a big event. The ceremony grows, deploy frequency drops, and nobody in the room decided any of it.

| Aspect | Deploy | Release |
| --- | --- | --- |
| What moves | Code on the server | Screen the user sees |
| When | Any time | When ready |
| Reversal | Run previous version | Block the flag |
| Blast radius | Every user | The set you chose |

Every row in that table is a consequence except the last one. If you can decide the blast radius in advance, a failure stops being something that detonates beyond your control and becomes something you read off a chart. The other rows describe the machinery that makes that one possible.

Here is a concrete case. You are adding a new discount rule to the order total calculation in an e-commerce service. Existing logic multiplies unit price by quantity and adds shipping and tax. The new logic also applies a member tier discount. Deploy it and release immediately, and every user's cart total changes on the first request.

Money is the category that cannot be quietly wrong. When it is wrong, users see it on screen and write to you within minutes. Deploy without releasing, by contrast, means the code is live and nobody is walking the new path. And when you need to reverse course you are not touching a deployment pipeline. You are flipping one setting.

## The separation costs one decision point

When people hear feature flags they picture a management console and a dashboard. That picture is backwards. Start with a boolean. The console is a liability you add later, and building it first is how a project stalls before shipping anything.

```python
FEATURE_DISCOUNT_TIER = "discount_tier_v2"

def total_price(user, items):
 if not flags.enabled(FEATURE_DISCOUNT_TIER, user):
 return legacy_total(user, items)
 return new_total(user, items)
```

The call site stays as is, or changes by one line. That is enough to ship today, wait a day, and open the flag later. Three decisions now sit at three separate times, which means you have room to reason about each one.

Here is where most teams fail. They scatter flag reads through the middle of business logic. If every lookup re-reads configuration, then inside a single request the first half can take the new path and the second half can take the old one. For values where consistency matters, money above all, that is not a code smell. It is a bug.

```python
def handle_order(req, ctx):
 use_new = flags.enabled("order_total_v2", ctx.user)
 return build_order(req, ctx, use_new=use_new)
```

Decide once at the entry point and pass the result down. One rule, no function re-reads configuration, and the branches converge into a single place. Testing gets easier too, because you only have to cover the true case and the false case. The number of cases stops multiplying.

Batch jobs are a different flavor. Nightly jobs rarely make sense per user, so express on and off as a boolean rather than a percentage, and write the reasoning into the log. Share the mechanism, then adapt the vocabulary to the context.

## Your default must fail closed

If you keep exactly one rule, keep this one. When the flag system cannot answer, the answer is off. The line is invisible on ordinary days and it is the only thing standing between you and untested code running live during an incident.

The reasoning is straightforward. When the config store goes down briefly, your flags enter an undecided state. If the default is on, that outage opens the unverified path for everyone at the exact moment the system is already under stress. Code that behaves fine under normal load often behaves differently under load. With off as the default, the same outage quietly routes you back to a path you have already exercised.

```python
def enabled(name, user):
 try:
 return _store.read(name, user)
 except Exception:
 _metrics.increment("flag_fallback", {"flag": name})
 return False
```

There is one exception. A kill switch that blocks a dangerous path may want the opposite behavior, because being unable to decide is itself a reason to block. So the rule reads like this. A flag that grants users a change defaults to off. A flag that blocks risk defaults to on. Write which is which in the registry and you avoid the argument later.

Propagation delay belongs in the same calculation. If you cache lookups, your kill switch gets slower. Thirty seconds means that in the worst case half a minute of traffic still rides the new path. If you cannot accept that, shorten the cache or build a faster path for switches you need to trip. Measure this number rather than estimating it.

And log the state. During a postmortem, if you cannot answer whether the feature was on for that user at that time, then whatever you observed was not a record. Flag name, state, and the identifier you decided on is enough.

## What a flag will not save you from

Some honesty is required. Flags do not dissolve every fear, and pretending otherwise produces false confidence, which is worse than no confidence at all. Knowing the limits is part of the discipline.

Schema changes are the clearest case. Dropping a column or changing a type is the point where rollback becomes physically difficult, and wrapping that in a flag gives you nothing to fall back on. Use a different method instead. Add the new column, write the same value to both columns for a while, move reads to the new one, then drop the old one.

Each step in that approach is its own deploy, so the blast radius stays small. A flag can show up between steps, but it does not replace the method.

Performance is the same story. If the new logic turns one query into three, it is still slow after you turn the flag on. A flag controls exposure. It does not make code fast. Trying to solve latency with a flag only means you discover it later.

The categories where flags genuinely help are also clear. External integrations you do not control, UI changes users will definitely notice, and the change your reviewer approved without comment. Code that draws a 'not sure about this' reaction is the riskiest in the practice, and benefits most from a gate.

So the triage rule can stay simple. Changes you can reverse, gate with a flag. Changes you cannot reverse, split into stages. And if one deploy bundles ten behaviors, a flag turns the rollout from a test into a wager. Splitting work into reversible units happens outside the flag system, and it is usually the higher leverage task.

## Before you claim you can roll back

Believing you can roll back is hope, not a capability. For it to be a capability it has to be a number. Start by measuring how many seconds pass between flipping the flag off and the change actually disappearing from every production instance.

Here is a small case showing what the missing number costs. A team was refactoring notification delivery. The code came out cleaner and all tests passed. At six in the evening a user filed a ticket. Text messages were not arriving. The cause was a change in join order in a lookup query. The refactor was believed to preserve behavior, but the order the data depended on had shifted, and messages for certain accounts were dropped silently. They spent three hours in logs and could not revert, because the schema had already moved forward. The expensive part was not the code. It was the decision. With a flag, the code would have shipped and stayed closed, and the fix would have been one setting.

Write down three things before you release. First the exposure target, written as a number, because five internal accounts is auditable while a few people is not. Second the observation window. Third the rollback time.

Observation windows get set carelessly. If you open a flag and check back in thirty minutes, you will not catch anything that surfaces on a weekly rhythm. Payment cutoff times, month end settlement, nightly batch jobs. These defects only appear at particular hours, which is why four days to a week is the right floor.

Kill switches have to be rehearsed to exist. A switch that is only documented does not exist, and an untested blocking path is almost always slower than expected. The item skipped most often is in-flight requests. What happens to a request that already started and was routed to the new path when you flip the switch off? For values like money where consistency matters, let in-flight requests finish and send only new requests back to the old path.

Decide about automatic blocking early too. Tripping the switch yourself when a threshold is crossed is fast, but a false positive can turn off a legitimate feature. For small teams, detect automatically and confirm manually tends to work better. An alert that reaches somebody immediately beats a switch that acts alone.

## Three things you can write down today

A rule that lives only in prose changes nothing, so here are three things you can do right after reading this.

First, think about your most recent deploys and pick the one that made you nervous. You do not need to open the code. Write down whether a flag could have been inserted into that change, and the answer usually shows itself.

Second, open your repo and choose the single file responsible for flag decisions. That file becomes the gate every lookup passes through, and you collect exception handling and metrics there. Keeping the gate in one place is easier to maintain the fewer people you have.

Third, separate the release date from the deploy date on your calendar. Deploy Tuesday, release Thursday. Once that rhythm exists, you stop being forced to reverse an urgent change under pressure.

These three are the minimum for a reason. When deploy and release land at different times, you have room to reason about each of them separately. The courage to ship often is not the courage to make a change large. It is the confidence that you do not have to make it large.

The remaining questions fall behind this one. How short a flag should live before it turns into debt, and where to open first for fastest signal, both depend on your situation. Put your team's procedure on top of this structure and it will hold. For the fuller sequence, the attached ebook walks through it in more depth.
