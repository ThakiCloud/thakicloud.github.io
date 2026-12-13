---
title: "The Morning the Race of Seconds Became a Negotiation of Hours"
excerpt: "GPT-6.3 Astra raised serving speed by 25% while letting a single task run for up to 24 hours without rest. On the morning the unit of competition moves from 'how fast it answers' to 'how long it works and what it spends per task,' the question an enterprise must answer is no longer 'which model is faster' but 'who will manage the long work.'"
seo_title: "The 24-Hour Agent: The Morning the Unit of AI Competition Changed from Seconds to Hours"
seo_description: "OpenAI GPT-6.3 Astra's 'persistent mode' runs autonomously for up to 24 hours on a single task. This post analyzes why cost per task drops to one-tenth, why the score rises the longer it works, and the 'safe long-run execution management' question left for enterprises."
date: 2026-12-14
last_modified_at: 2026-12-14
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
lang: en
canonical_url: https://thakicloud.com/tech-blog/en/agentops/from-seconds-to-hours-agent-race-unit-change/
tags:
  - ai-agent
  - autonomous-agent
  - agent-orchestration
  - inference-cost
  - gpt-6-3-astra
  - enterprise-ai
  - agent-governance
  - model-routing
categories:
  - agentops
---

The GPT-6.3 Astra that OpenAI released on the 13th carries two numbers in its announcement material that point in opposite directions. One is that serving speed is 25% higher than the previous generation. Token prices stayed the same, only the speed went up. The other is that the same model can now stay on a single task for up to 24 hours without rest. In other words, one measures how fast it answers, and the other measures how long it works. When both show up at the same time, the unit by which AI competition is measured quietly changes. This is the morning that decides what axis "the value of AI" will be measured on from tomorrow on, not which benchmark a model led by a few points. The core of today's news is that unit change. To grasp how large the change is, the two numbers need to be unpacked one by one.

## Two Numbers Pointing in Opposite Directions

GPT-6.3 Astra arrived just three weeks after the previous generation, GPT-6.2. What changed in that short span was not only the scores. API prices are the same as the previous generation. Input is $8 per million tokens, cached input is $0.40, and output is $40. With unit prices unchanged, serving speed in standard mode and fast mode is up 25%. By OpenAI's measure, it is the fastest frontier model ever.

A year ago, that fact alone would have been the headline. Twenty-five percent faster at the same price would have been enough. The race was measured by how quickly the answer arrived and how fast tokens poured out. Now that number has become background. The real news this time comes from a feature that did not exist until yesterday. Codex and the Responses API have a feature called "persistent mode". A single request runs on its own for up to 24 hours. The model does not produce one answer and stop. It stays on a task for hours, up to two days, and keeps working. "How fast it answers" and "how long it works" are not the same question. The yardstick itself has moved.

## Where "Fast" Comes Off the Yardstick

The numbers back this up. On the agentic coding benchmark Terminal-Bench 4.1, GPT-6.3 Astra recorded 67.3%, above both Gemini 4 Neon's 61.2% and Claude Fable 5.2's 65.8%. The gap itself is not large. By score alone, the read is "the competition is tight". But cost per task is a different story. Astra was $4.40, and Fable was $49.98. About one-tenth.

This gap cannot be explained by a single factor. The composition of agent tasks has changed. The independent research firm Explainx points out that in GPT-6.3's task costs, "reasoning tokens" make up a larger share than "answer tokens". In other words, cost is decided not by how much the model says but by how much it thinks internally. Context pricing tiers and the economics of cached input determine the real cost of agent workloads. A "fast" model is cheap when it thinks a little and answers. A "slow" model is expensive when it thinks a lot to produce a result. The question an enterprise should ask shifts from "which one is faster" to "which one finishes a task cheaply".

Let's look at why the unit of a "task" has become more important than the unit of a "token". One job for an agent is not made of a single query and a single response. It is a long journey that repeats thinking, calling a tool, checking the result, and fixing it again. At each stage, reasoning tokens are consumed, and the sum of that consumption is exactly the "cost per task". What an enterprise actually pays for is not a single response but a job carried through to completion. So the question "which model is cheaper per token" has to become the question "which model finishes a job cheaply".

The $0.40 cached input becomes a variable here. Once an agent starts spinning the same context over and over, the cached input rate decides most of the bill. Even with the same token prices, a model that thinks more and a billing structure that reuses context make cost per task come out differently. The race over "fast" quietly translates into a race over "cost per task".

This trend is not confined to OpenAI. Of Anthropic's revenue from January to September, the year it went public in November, 79% is usage-based revenue that scales with API calls and agent task volume. The moment revenue scales with usage, "price per task" becomes an axis of competition that suppliers and enterprises race on together. For Korean companies that provide services by routing global frontier models, this is the point where model routing policy and budget calculations need to be readjusted.

For an enterprise, this trend means the criteria for choosing a model must be redesigned. Before, the comparison was "which one is fast, which one is smart, which one is cheap". Now it is "for the one job I want to hand off, what is the total cost, and can that process be controlled safely". The benchmarks worth consulting do not end at one speed test. Cost-per-task tests and execution environment tests by autonomy level come up with equal weight. It means the center of competition is moving from a model's performance numbers to the economics of turning that performance into actual work.

## Why It Gets Smarter the Longer It Works

There is another number that explains the unit change. When persistent mode runs autonomously for up to 24 hours, the score on difficult mathematical research problems rises from 67.3% to 78.5%. The kernel generation benchmark also goes up from 60.8% to 76.5%. The model works better the longer it works. It does not just endure time. It spends the added time on more reasoning and turns the task into a better result.

It is the same principle as people producing better output when given more time. The model spends its added time re-checking its own work and fixing errors. The harder the problem, the wider the gap between "stopping at the first answer" and "thinking a few hours longer". That is why the score rises by double digits under persistent mode. Time is no longer a cost to be minimized. It becomes a variable that raises quality.

Here, "time" is revalued. In the past, time was something to save, because lower latency was better. Now time is something to spend. An enterprise buys "24 hours of thinking" and receives a result 10 points higher in return. The unit of competition has moved from "how fast per token" to "how much per task". This is the morning when a negotiation of hours and dollars began, not a race measured in seconds.

OpenAI's move of freezing prices while quickly raising speed and features can also be read as a signal. It means model capability is being commoditized into an "infrastructure product". The assessment that frontier model competition is at a turning point, moving from "fast answers" to "long agent runs", is in the same context. The weight of competition is shifting from "one model" to "how long, and how cheaply, that model can keep running work".

## What Enterprises Gain, and What They Cannot Set Aside

The ability of a model that works on its own for 24 hours is, turned around, a responsibility that did not exist before. When models worked in seconds, a job that went wrong could be cut off right away. In the era of 24-hour work, sessions, context, and cost must be managed continuously. Which model is running the job, how much has been spent so far, at which stage it went off track, whether it can be stopped midway, whose responsibility it is after it ends. The model company does not answer these questions on your behalf. They are questions the "execution environment" that runs the job must answer.

Concretely, "managing long work" becomes a position where answers to a set of questions are always ready in advance. You can see which session the job is running in, which model it is calling, and how much cost has accumulated. The boundary of permissions is set, it can be stopped at any time, and it is defined how the audit log records the process if something goes wrong. This is not a feature the model carries on its own. It is the work of a layer that sits on top of the model and watches the job.

The implications for the domestic market can be read in three directions. First, inference cost competition has moved to "cost per task" and the economics of cached input, so enterprises running long agent workloads must rework how they calculate cost. Second, persistent mode and native audio and video understanding open use cases such as long-running autonomous coding agents and video-based inspection, so the demand structure for APIs changes. Third, when model capability is commoditized as infrastructure, enterprise AI budgets move from buying models to agent platforms and orchestration layers. Money does not flow to the model that answers well. It flows to the environment that runs those answers safely and under control.

The frontier model's ability, shown in the same announcement, to read speaking tone, background sound, and subtle movement, and to go back into the section of a one-hour video it missed at first, points in the same direction. The wider the range of tasks an agent takes on, the clearer it becomes that the side holding, isolating, controlling, and leaving an audit trail for that task is empty. Capability pours out of the model. The layer that manages execution is a seat the enterprise has to fill itself.

## The Lens on This Morning's News

Seen through a single lens, this morning's news narrows to one line. The model has gained the ability to work for a long time. What remains is the ability to manage that long work safely.

This is where Paxis, ThakiCloud's Agent-Native Cloud, fits in. Paxis is not a model. It is a product that places an execution platform on top of models. It is a shipped product, and it treats the resources that answer the questions above as first-class. Skills, Tools, Policies, Audit Logs. Autonomy is governed step by step from L0 to L3, only tasks that pass a policy gate are executed, and every step is left in the audit log. Execution happens in an isolated sandbox, so if a 24-hour autonomous task goes off track, it does not spread to its surroundings. MCP connectors and a skill market connect it to existing tools, and CostRouter selects the model per task, matching difficulty and cost. For finance, public sector, and manufacturing customers who must keep core data inside the organization, the ai-platform sovereign or on-premises Kubernetes execution environment is also provided.

In the language of the unit change, it sums up like this. As competition moves from "seconds" to "hours" and "price per task", the value of a model lies in being able to think for a long time, and the value of an execution platform lies in managing long work safely, cheaply, and with an audit trail. The model answers "how far it can go". Paxis answers "what can be entrusted, and on what terms". That is the role that only begins to be visible at the moment 24-hour work starts.

## References

This post was written by synthesizing the news below.

- OpenAI, [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- Weekly Dong-A, ['Usage-Based' Revenue Structure: The Question Anthropic's IPO Poses to Korean Companies](https://weekly.donga.com/3/all/11/6497563/1)
