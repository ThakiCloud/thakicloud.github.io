---
title: "The Day OpenAI Put a Price on Speed"
excerpt: "OpenAI is replacing its weekly active users metric with time-discounted revenue ahead of its IPO. The same day, Anthropic disclosed that most Claude models released in 2026 were trained on less than 10^26 FLOPs, and news that MiniMax M4 took first place in Agent Arena sent its stock up as much as 48%. This post looks at why the yardstick of AI competition is moving from capability to the value of time and completed work."
seo_title: "OpenAI's shift to time-discounted revenue: the day AI competition's yardstick changed"
seo_description: "OpenAI is switching its weekly active users metric to time-discounted revenue ahead of its IPO. Alongside Anthropic's 10^26 FLOPs training disclosure, MiniMax M4's first place in Agent Arena, and a 48% stock jump, this post analyzes why the unit of AI competition is moving from capability to the value of time and completed work."
date: 2026-12-05
last_modified_at: 2026-12-05
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/openai-time-discounted-revenue-pricing-speed/"
tags:
  - openai
  - time-discounted-revenue
  - ai-economics
  - agent-ops
  - model-routing
  - ai-governance
categories:
  - news
---

If you run business work through AI agents, the most important news this week is that OpenAI has swapped its weekly active users metric for time-discounted revenue. This is not a story about which model got stronger.

Ahead of its IPO, OpenAI decided to replace user growth benchmarks like weekly active users with this metric and make it a core business indicator. The announcement came from President Greg Brockman. At first it reads like an internal management judgment. But put it together with two other stories from the same day and the picture changes. This is a signal that the industry's yardstick is being reset. This post makes one point: the axis of competition in the AI industry is moving from capability to the value of time. We will look at the metric, then the frontier, then the market, in that order.

![The value that arrives now, and the value that arrives far away](/assets/images/openai-time-discounted-revenue-pricing-speed-hero.webp)
*A visual metaphor for the article's key idea. Value that arrives today is bright, and the same value arriving far in the future is faint.*

## A Metric That Puts a Price on Time

In finance, the same 100 won is worth different amounts depending on when it arrives. Money that arrives tomorrow is worth more than money that arrives a year from now. That is discounting. OpenAI has applied exactly this to revenue.

Time-discounted revenue is a number that says the total amount of revenue is not the whole story. It is a value weighted by how fast revenue arrives. The meaning of the swap is simple. OpenAI now sets the value of its product by how quickly it converts into customer money. Scale of usage no longer measures it.

To make this concrete, let us set up one example. Imagine a product that saves you one hour of business work every day. A product that starts saving that hour today has the highest present value. If the same product saves you one hour only after two years, the total is the same, but the value measured in today's terms is smaller. In the era of user growth, the question "how many people use it" was enough. In the era of discount rates, the question becomes "when does that usage turn into money".

Agent work is a stream that repeats every day. Because time is saved day after day, discounting this stream is a more honest calculation than a one-time purchase price.

Why did this change come now? An IPO is the moment when investors reprice the company. The era of buying a user growth narrative is over. The number they are watching now is the discount rate. This move reveals, from the position of the company's core metric, that the era of capability competition has entered the era of value settlement.

What is being replaced is not only the metric. The industry's vocabulary changes. Capability competition was conducted in the vocabulary of benchmarks and parameters. The vocabulary going forward is completion, speed, and cost. The two vocabularies do not measure the same thing.

A company that changes its metric changes its behavior. A company that makes time-discounted revenue its primary metric tilts its decision-making toward shortening the stretch from launch speed and adoption time to results. It becomes a company that chooses how fast value arrives over how wide its features are.

## Two Faces of the Word "Speed"

The same day, on the opposite side of the capability frontier, "speed" was used in a different sense. Anthropic Chief Scientist Jared Kaplan said that using pretraining loss as a "speed limit" is not sufficient as a safety measure. He also warned about recursive leaps in AI capability. The safety debate is latched onto the question of how fast a model can be made to run.

Kaplan's point is that a single loss number cannot slow capability down. The number that drops during training tells you how well the model is learning. But it does not tell you what the model can now do in the world. If a model suddenly leaps in capability through its own development, a line drawn in advance may not hold.

And the same day, Anthropic Chief Responsible Scaling Officer Sam McCandlish disclosed a number. Most Claude models released in 2026 were trained on less than 10^26 FLOPs. The systems that pushed the frontier of capability fall in this category as well. The disclosure came in the context of holding a lower bar for AI.

It also stands out that the same company, on the same day, was speaking from two different seats. The chief scientist said the safety line is hard to call slow enough, and the chief responsible scaling officer disclosed the actual compute line below which this year's models came out. It was a week when the company's words about "speed" came from two seats.

Look at this number more closely and it means most of the models that came out this year fall below the compute line of 10^26 FLOPs, including the systems that pushed the frontier. The cost of producing a new frontier is going down. Launch cycles are very likely to shorten accordingly. If more models come out in a year, choosing which model for which work shifts from a one-time decision to a recurring operational task.

Read the two disclosures side by side and you can see that the price of capability is falling. The frontier keeps rising. The compute that has to rise with it no longer scales proportionally. Pushing capability forward stops being expensive.

In that situation, the "fast" of the safety debate and the "fast" of the revenue metric sit on the same axis. The model room is no longer the whole battlefield. The cheaper capability gets, the more what remains as value is how much work gets finished, and how fast.

## The Direction the Market Priced First

In the same week, the market reacted to this direction with a number. MiniMax's new model M4 was selected as number one in the open model category of Agent Arena in an independent evaluation. After that news came out, MiniMax's stock rose as much as 48% on the Hong Kong exchange.

48% for a single piece of news is a rare number. And what pulled the stock up 48% was not a new chip or a data center. It was a standing in Agent Arena.

Look at what the investors priced. It is agent capability. And the number one spot in Agent Arena was taken by an open model. The unit price of one unit of agent work is being pushed from both ends. The price of frontier capability is coming down. Open models are already inside the agent arena.

Line up this week's three numbers in one row and the logic connects. The compute line of the frontier comes down, open models enter the agent arena, and the market attaches a price tag called stock price to the agent capability of those open models. One link is still missing in this chain: the companies that use them.

```mermaid
flowchart TB
    T["This week's signal<br>the axis of competition moves from capability to time"]
    T --> S1["OpenAI swaps its metric<br>time-discounted revenue as the core indicator"]
    T --> S2["The frontier's compute line falls<br>most 2026 Claude models below 10^26 FLOPs"]
    T --> S3["The market's price tag<br>M4 tops Agent Arena open models, stock up to 48%"]
    S1 --> B["The buying side's new questions<br>completed work, model, cost, arrival speed of results"]
    S2 --> B
    S3 --> B
```

*Figure. The shape of this week's news. Three signals that the axis of competition is moving from capability to time lead to the buying side's new questions.*

One word to stop at: "independent evaluation." The place where M4's first-place result came out is, in the end, an independent evaluation too, and this week a dispute over access to evaluators came back as well. After the claim that access for independent evaluator Apollo was restricted, OpenAI CFO Sarah Friar denied the point that she had reversed the promise to provide "staff-level" embedded access. It is a time when whether evaluation happens only inside the company or also outside is a variable that affects purchase decisions.

When the unit price falls, the value of the layer on top of it rises. It is the layer that converts capability into completed work and shows that the work was completed.

## What the Buying Side Should Measure Next

When vendors start measuring with time-discounted revenue, the buying side has to change its yardstick too. Usage counts and seat counts are numbers from the previous era.

The four questions companies have to answer starting next year are: the work the agent completed, the model that performed it, the cost incurred, and how fast the result arrived.

And the timing for this preparation is now. The work of setting next year's budget is already underway, and a team that walks in with numbers in the old language in a year when the budget's language changes loses control of the narrative.

Without an answer to each of these questions, the budget conversation loses its center. That is because, in a room where you must defend next year's budget with nothing but an explanation that the AI team worked hard, the vendor side has already started speaking in the present value of time. With answers, the conversation changes. You can speak in terms of what work was finished, when, and how cheaply.

The value of automation is the discount rate applied to the time the work saved. That means the value of automation is not fixed. The same work is worth different amounts depending on when it is finished. The calculation that finishing it this quarter is worth more than finishing it next spring holds. It is the moment when a company's AI budget has become a number to be computed with a discount rate.

Here the scattered operational conditions come together in one place. Model selection per task, evidence of completed work, the level of autonomy to delegate, and where execution runs. These four are the conditions for working on the new yardstick.

The hardest of these is evidence of completed work. Completion is not proven by token counts or call counts. If you leave a record at the moment work is done, that record becomes the subject of next year's budget meeting.

## The Lens That Connects These Points

These questions are already organized as feature requirements of an Agent-Native Cloud. ThakiCloud's Paxis (the v1.1 full product) handles these points as first-class resources.

CostRouter picks the model that follows a task. In a world where the price of capability is falling and open models are filling the agent arena, which model goes with which task is a budget decision.

Skills, Tools, Policies, and Audit Logs are first-class resources. Which agent completed which work under which policy is answered by the audit log. When model selection is decided by policy and every action leaves a log, what work finished with which model and at what cost becomes a queryable record that does not depend on the operations team's memory.

The level of delegation is not left to trust. Autonomy is governed by L0 through L3 governance, every action that passes a policy gate leaves a log, and execution runs inside isolated sandboxes. External tools are brought in through MCP connectors and the skill marketplace, and the sovereign and on-prem K8s base (ai-platform) decides where work runs.

Where work runs is not a detail. Once capability starts being measured in the present value of time, the distance of the execution environment becomes part of the speed and cost calculation.

In a world where the vendor's north star is time-discounted revenue, the company's north star is Automated Successful Work, that is, work finished through automation. Paxis sits in the layer where the value of that work is calculated and proven.

## A Short Outlook

The next benchmark war will not be fought with parameters. It will be fought with the value of an hour. In its next earnings release, OpenAI is likely to speak in the time value of the work its product finished. Companies will start comparing agents by discount rate.

When that happens, the review standard for corporate AI budgets changes too. The question that comes up in budget meetings becomes what work was finished, how fast, and how cheaply. The company that first publishes the average completion time and completion cost per task takes the industry's benchmark first.

This week's news compresses into one line. Capability is getting cheaper. Time is getting more expensive. That is why the protagonist of this week's morning news was not a model but a yardstick. The side that prices time first opens the next chapter.

## References

This post was written by combining the following news.

- HuggingNews, [Anthropic Says Most 2026 Claude Models Trained Below 10^26 FLOPs in Defense of Lower AI Threshold](https://huggingnews.com/ai/anthropic-says-most-2026-claude-models-trained-below-1026-flops-in-defen-60ad2cd0)
- HuggingNews, [MiniMax Jumps 48% as M4 Tops Agent Arena Among Open Models](https://huggingnews.com/ai/minimax-jumps-48percent-as-m4-tops-agent-arena-among-open-models-a0b68bcb)
- HuggingNews, [Anthropic Rejects Pretraining Loss as AI Safety Gate, Warns of Recursive Leaps](https://huggingnews.com/ai/anthropic-rejects-pretraining-loss-as-ai-safety-gate-warns-of-recursive-8e81da2d)
- HuggingNews, [OpenAI CFO Defends Safety Record After Evaluator Apollo Alleges Restricted Access](https://huggingnews.com/ai/openai-cfo-defends-safety-record-after-evaluator-apollo-alleges-restrict-57d466eb)
- HuggingNews, [OpenAI Shifts North Star Metric to Time-Discounted Revenue Ahead of IPO](https://huggingnews.com/ai/openai-shifts-north-star-metric-to-time-discounted-revenue-ahead-of-ipo-a7b232c4)
