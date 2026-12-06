---
title: "The Weights Are Open, the Documentation Is Not"
excerpt: "DeepSeek removed its AI systemic risk management policy summary from its own website on December 4. That document was the starting point behind Bloomberg's and Reuters' reports on open-source restrictions. The same week brought rising GPU rental prices and lowered forecasts for China accelerator shipments. This post looks at why all three of the vendor's faces, policy, price, and supply, moved in a single week, and the ledger a company should hold instead."
seo_title: "DeepSeek's safety policy retraction: the day open-model policy documents became the variable"
seo_description: "DeepSeek removed its AI systemic risk management policy summary on December 4. Alongside rising GPU rental prices and Morgan Stanley's lowered China accelerator shipment forecasts, this post analyzes why all three of the vendor's faces, policy, price, and supply, moved in a single week."
date: 2026-12-06
last_modified_at: 2026-12-07
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/deepseek-safety-policy-retraction-vendor-variables/"
tags:
  - deepseek
  - ai-governance
  - open-models
  - gpu-costs
  - hbm-supply
  - audit-logs
  - policy-gates
categories:
  - news
---

An open model in production now carries one more risk than it did last quarter. The risk that the vendor's policy document disappears. On December 4, DeepSeek removed its AI systemic risk management policy summary from its own website. That document was the starting point behind the open-source restriction reports from Bloomberg and Reuters.

Seen on its own, the event looks small. One document vanished from a website. Read that week's news together and the scale changes. In a single week, all three of the vendor's faces moved. Policy, price, and supply. This post asks one question. When you deploy an open model, what exactly is the thing you call the deployed model, and how does a company hold onto it while it keeps changing?

![A policy document dissolving, and a ledger that stays](/assets/images/deepseek-safety-policy-retraction-vendor-variables-hero.webp)
*While all three vendor faces, policy, price, and supply, moved in a single week, the production model's weights stayed frozen.*

## The Document Moved Before the Model

Start with the facts. On December 4, DeepSeek deleted its AI systemic risk management policy summary from its official website. Before the deletion, the document was already at the center of media coverage. Bloomberg and Reuters ran reports on open-source restrictions, and the document at the origin of those reports was that policy summary. The sequence is simple. The vendor published a policy document, the media reported on it, and the vendor deleted the document.

It is worth revisiting the subject of those reports, open-source restrictions. The question underneath is whether this model, and the ones to come, will stay open. For the vendor, it may be a door for policy experimentation. For a company running the model in production, it is an entirely different question. Whether the operating conditions of the service will change, which is a business continuity question. The file sits on my disk, but the conditions under which that file remains valid still live on the vendor's website.

What this event leaves behind is not the content of the document but the question that the document can be deleted. A company signed no contract with that document. And yet it moves together with the operating conditions of the services running on the model. If the document can be erased, yesterday's verification is not today's knowledge. The version of the model I deployed and the version of the policy the vendor was publishing that day were two separate things. Measuring the distance between the two is now on the user's side.

## The Safety Debate Is Now Fought in Documents

The retraction did not arrive alone. The same week brought two statements from different camps. Blaise Mettriel, the head of the UK's MI6, warned in a speech in Doha that recursive self-improvement in AI models is imminent, and that if it becomes real, systems could autonomously enhance their capabilities related to chemical and biological weapons. From the other side, Jaan Tallinn, a Skype co-founder and Anthropic investor, told the BBC that if AI development is not stopped, humanity could face extinction within a few years, and he called for a moratorium, a temporary pause in AI training.

What the two statements share when read together is that change is moving faster than control. When a national intelligence chief and a private investor point in the same direction from their respective positions, the form of the industry's answer changes. It moves from white papers to documents. There is a reason DeepSeek's retraction reads as heavier this week than it would have a month ago. The document itself has become the object of the debate. Safety policy is shifting from a text meant to reassure regulators into a document that gets reported, retracted, and cited as a regulatory benchmark.

Take it one step further and both statements demand proof. The warning that self-improvement is imminent means you must show that you can control the speed. The call for a moratorium means you must be able to record how far training has gotten. That is why the language of the safety debate is moving into documents. Control asserted in words now has to be demonstrated in writing.

## The Same Week, the Vendor's Other Two Faces Moved

In the same week, the vendor's other two faces moved as well. Elon Musk said that rental prices for large GPU blocks with high-quality networking at SpaceX are rising significantly, and added that prices in other segments are not moving the same way. The other face is supply. Citing HBM supply gaps, Morgan Stanley lowered its forecasts for China's domestic AI accelerator shipments to 4.64 million units in 2027 and 6.61 million units in 2028.

The three events look unrelated on the surface. One is a document, one is a price, and one is a shipment forecast. But all three point at the same place. The assumption that the terms of the relationship with the vendor are stable. A year ago, most answers to the question whether the terms I chose will be maintained were yes. This week, that answer split in three directions at once. What got more expensive was not the model. It is the uncertainty about the state of the model.

Look at the two reports in detail and the cost movement is not flat. What Musk pointed to is the price of large blocks with high-quality networking, which means network quality has become a variable in price differentiation. Morgan Stanley's downward revision rests on HBM supply gaps, with the calculation that the bottleneck can start on the memory supply side. Prices are moving up and volumes are moving down. In a company's cost calculation, both act in the same direction. Added burden.

## The Assumption That Broke This Week: Fixed at the Moment of Download

The most solid assumption in open model adoption was fixed at the moment of download. Once the weights land on my disk, the model is mine. Changes on the vendor's website were not my problem, and price swings could be absorbed by rebidding. That is why open source was treated as a hedge against vendor risk. The assumption stood on one premise. The weights are the model.

This week, that assumption cracked in two places. One is the policy surface. The story of the document DeepSeek removed. The other is subtler. The capability surface. Attaching a 22.8 MB adapter to the frozen Qwen4-35B-A3B model lifted its LiveCodeBench v6 score to 66.7%. With the same adapter, the AIME 2024 score moved from 86.7% to 93.3%, and AIME 2025 recorded 90%.

The adapter is 22.8 MB. Against model weights, it is effectively nothing. But the moment this light file attaches, the AIME 2024 score moves 6.6 percentage points. From a deployment standpoint, these light files are the hardest component to manage. They are small, and attaching or detaching one does not make the system raise an alarm. If a small file changes behavior, it should get the same treatment as a large patch that trips the warning lights.

The weights did not move. They were frozen. And yet the behavior of what runs in production changed a lot. The model in production is not a file. It is a configuration. The weights, the adapter, the execution environment, and the policy document the vendor was publishing that day. All of that combined is what the user experiences. And this week, every component of that configuration except the weights moved. The policy was deleted, prices rose, the supply forecast was cut, and a new adapter changed behavior on top of the same weights.

```mermaid
flowchart TB
    subgraph CFG["The production model is a configuration, not a file"]
        W["Weights<br/>frozen, no change this week"]
        AD["Adapter, 22.8 MB<br/>newly attached, scores moved"]
        ENV["Execution environment<br/>GPU rental prices rising"]
        POL["Vendor policy document<br/>deleted on December 4"]
    end
    W --> UX["The model state the user actually experiences"]
    AD --> UX
    ENV --> UX
    POL --> UX
    class W fixed
    class AD,ENV,POL moved
    classDef fixed fill:#e9f2e9,stroke:#4a7c4a
    classDef moved fill:#fdecec,stroke:#b04a4a
```

*The four components of the production configuration. Red moved this week; green stayed frozen. The model state a user experiences is the sum of the four, not the file.*

A contrasting fact from the same week. Google DeepMind published a GitHub repository in which it reorganized tens of thousands of mathematics papers from the 1700s to the present with AI, reportedly finding errors in centuries of mathematical research. It is a striking case of AI-driven auditing. But it also exposes another gap. The industry can audit centuries of mathematics with AI, yet a company cannot answer which policy version its model ran under yesterday.

## The Questions a Buyer Must Hold

The question a buyer must hold is not which model is safe. It is in what state the model was running. Concretely, four things. You need to know the weight version and which adapter was attached. You need to be able to confirm which policy the vendor was operating that day and where the model ran. And you need to record what actions the agent took and at what cost they ended.

If those four are in a ledger, then when the vendor deletes a document, the company can answer too. What we ran was this version, and the policy at that time was the document that existed then. Without the ledger, every policy change becomes an unexpected event.

Development organizations have already solved a similar problem once. Dependency management. Code builds use a lockfile that records which version of which library went in. The same code produces different results if that file differs, which is why releases always ship with it. Model dependencies need the same kind of file. A record that binds the weight version, the adapter, the policy snapshot, and the execution environment on one sheet. Whatever the vendor changes next week, the definition of what ran yesterday stays inside that ledger.

In the end, what is needed is the way the source code world already works. Nobody deploys the latest code. You deploy a tagged version and leave a log. Model dependencies are in the same position. The difference is only that, until now, there has been no tool to tag the state of a model, because the model is a service and its state lives on the vendor's side. That is why this week's news, though it looks like a trivial event on the surface, is a turning point. The era has arrived in which users have to measure their distance from the vendor.

## Reading This Week's News Through One Lens

Read the three faces, policy, price, and supply, through the lens of an Agent-Native Cloud, and the layer that absorbs the volatility becomes concrete. ThakiCloud's Paxis (v1.1, the official product) treats Skills, Tools, Policies, and Audit Logs as first-class resources. The design maps one to one onto this week's news.

Start with the policy face. Even when a vendor deletes a document, the company's policy gate does not disappear. Autonomy from L0 to L3 is governed by a governance layer that sets the limit of what an agent may do on its own, and only actions that pass the policy gate are executed. Every action leaves a record in the audit log. So the answer to which policy version an action passed under does not depend on memory. It is a queryable record.

The price face and the supply face are handled in the execution environment. Per-task model selection, with CostRouter, turns GPU price volatility into a routing decision instead of a budget shock. Where work runs is a variable. Sovereign and on-prem K8s-based (ai-platform) turns the supply risks of HBM gaps and rising rental prices into a choice of whether to run here or run there. Isolated sandbox execution, MCP connectors, and the skill market complete the picture. Tool dependencies are recorded at version granularity.

Open source was never a file from the start. It was a relationship. The weights are open. The documentation is not. What a company must hold is not the file but the ledger of that relationship. This week's news is the first page of that ledger. Paxis is the layer where that ledger is written.

## References

This post synthesizes the following news.

- HuggingNews, [DeepSeek Retracts AI Safety Policy That Prompted Open-Source Limit Reports](https://huggingnews.com/ai/deepseek-retracts-ai-safety-policy-that-prompted-open-source-limit-repor-73e7ed8d)
- HuggingNews, [MI6 Chief Warns Imminent AI Self-Improvement Could Enable Chemical, Biological Weapons](https://huggingnews.com/ai/mi6-chief-warns-imminent-ai-self-improvement-could-enable-chemical-biolo-7f43c7b1)
- HuggingNews, [Elon Musk Says Large-Block GPU Rental Prices Are Rising Significantly](https://huggingnews.com/ai/elon-musk-says-large-block-gpu-rental-prices-are-rising-significantly-714a6db5)
- HuggingNews, [Google DeepMind AI Finds Errors in Centuries of Math Research](https://huggingnews.com/ai/google-deepmind-ai-finds-errors-in-centuries-of-math-research-6b62217b)
- HuggingNews, [Anthropic Investor Jaan Tallinn Urges AI Training Moratorium to Prevent Extinction](https://huggingnews.com/ai/anthropic-investor-jaan-tallinn-urges-ai-training-moratorium-to-prevent-a51f10db)
- HuggingNews, [22.8 MB Adapter Lifts Qwen4-35B-A3B LiveCodeBench v6 Score to 66.7%](https://huggingnews.com/ai/228-mb-adapter-lifts-qwen4-35b-a3b-livecodebench-v6-score-to-667percent-6e9100e8)
- HuggingNews, [Morgan Stanley Lowers 2027-2028 China AI Accelerator Forecasts on HBM Supply Gaps](https://huggingnews.com/ai/morgan-stanley-lowers-2027-2028-china-ai-accelerator-forecasts-on-hbm-su-9fa2f3be)
