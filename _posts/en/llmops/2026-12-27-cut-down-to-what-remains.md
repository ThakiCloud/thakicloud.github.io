---
title: "Cutting Down to 0.5 Percent"
excerpt: "One developer is running an experiment that removes up to 99.5 percent of Qwen4-35B's neurons to build specialist models. That same morning Hugging Face expanded its local LLM leaderboard to 75 models, taking in an INT4 quantized model, and Nvidia declared it would go beyond chips into frontier models. Seven items on how subtraction becomes the shared language of model selection and permission design."
seo_title: "99.5 percent of neurons removed, and what subtraction does to the criteria for choosing | Today's AI News"
seo_description: "The Qwen4-35B experiment that removes 99.5 percent of neurons, Hugging Face's local LLM leaderboard expanding to 75 models, Nvidia's frontier model declaration, Amazon negotiating agent access to its store, and Mexico overtaking to become the top supplier of AI servers to the US. Why the criteria for what you keep are changing."
date: 2026-12-27
last_modified_at: 2026-12-27
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - model-pruning
  - quantization
  - model-routing
  - local-llm
  - agent-governance
  - audit-logs
  - sovereign-ai
  - paxis
categories:
  - llmops
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/cut-down-to-what-remains/"
---

For anyone who picks internal models and allocates call costs, one experiment from this morning will stay with you. Take a single thing from it: a model's value gets measured first on the side that keeps, not the side that adds.

## Cutting Down to 0.5 Percent

One developer is running an experiment that removes up to 99.5 percent of Qwen4-35B's neurons to build specialist models. The hypothesis under test is clear. A large language model does not move on a single core of inference so much as it works like a library, picking out the circuit that fits the task. The headline points in that direction too, toward cutting specific components out to make a specialist model.

A lot is still unconfirmed. The summary carries no figure for how performance moves when 99.5 percent is gone, and no reproduction steps. It is one developer's experiment, not an official benchmark result. On this much information it is not grounds for swapping out a production model.

Even so, the weight of this story comes from the size of the remainder. The premise that 0.5 percent survives means a hypothesis has reached the stage of public checking: that a model's value can move from knowing everything to being precise about a part. The fact that the library framing got attached points the same way. It is closer to an object you open to the volume you need than an object you use all at once.

Subtraction moved elsewhere the same morning. Hugging Face expanded its local LLM leaderboard to rank 75 models. Tencent's Hy4.1-flash INT4 joined as a new entry and debuted at 17th, and the same update fixed a scoring bug in NemoChonk. INT4 means 4-bit quantization, a way of lowering the precision of the weights. The first axis, cutting the number of neurons, and the second axis, cutting the width of each value in bits, pointed the same direction.

The summary does not give the leaderboard's scoring method or its evaluation categories. You cannot copy this table into a procurement document as it stands. What the count of 75 and the rank of 17 mean only gets fixed once you also write down which environment produced them and how. Every organization has to measure again with the work cases it actually has.

Whether the hypothesis holds or breaks, the unit of choice already shifts. The question that comes first stops being which model to use and becomes which circuit this task needs. That is where the case for a feature that assigns models task by task gets made first.

Read in units of circuits, the sentences in a procurement document change too. The question of which model to adopt allows one answer. The question of which circuit each task needs allows several answers, and asks separately whether you can swap them during operation. That is why an organization that leaves one cell in the table empty loses less later.

In operating terms it looks like this. Picking one model and using it for everything does not fit the circuit view. Summarization needs a circuit for summarizing, classification a circuit for classifying, drafting a circuit for drafting. Even if the weights stay the same, a record has to remain of which circuit gets pulled out and when.

## The Side That Adds Another Layer

News came from the other direction the same morning. Nvidia CEO Jensen Huang said the company will become a frontier AI model company. The plan is to build its own foundation models and compete with model labs such as OpenAI, and the headline spells out the competitive picture against incumbents like OpenAI and Google. The list of labs mentioned was cut off in the middle of the summary, and the size and launch timing of the in-house model are not given.

When the company that sells chips also holds a model of its own, the number of options looks like it shrinks, but the real change is elsewhere. It is that the serving price and the choice of model land inside one company. Once suppliers converge on one place, what is left for the user is a single question: whether replacement is possible at all.

This is also where subtraction and addition collide. Cutting circuits away to leave what remains pushes toward more options, while one company adding another layer pushes toward fewer. The two look like different calculations, but they ask the same question. It has to be settled whose hand holds the final say on assignment. An organization that has not settled that does not find choosing easier by lengthening its model list. A longer list and the ability to choose are separate problems.

When the company that makes chips also makes models, the incentive to tune them for its own chips grows along with it. The response left to the user is not to pin down the model itself. Designing the swap point in advance becomes a requirement here.

## What You Let In Carrying What

Amazon named Instinct its first AI agent partner. It is negotiating whether to allow the AI shopping assistants of Meta and OpenAI to access its store, and the negotiation is running after the partner was named. Access for Meta and OpenAI is not settled, and the specific terms of the Instinct deal are not in the summary. The source attribution for the item above was also cut off, so it cannot be confirmed.

Whether to open the path is the second question. What has to be answered first is what you let in carrying what. Once an external agent has a path of access, the unit of permission gets smaller. If you do not write down, by work unit, who can do what with which account, on which data, and which actions, there is nothing left to reconstruct after something goes wrong.

Blocking comes back around from the other side here. Deciding what you will not allow comes ahead of opening a path. An organization that writes a long list of what can be opened and one that writes down first what can be blocked get different results from the same negotiation. The first looks late for what it should have blocked once something goes wrong. The second can explain why it never opened in the first place.

The fact that the terms are not settled is itself something to record. Who comes in on what terms is not fixed yet, and it can change after it is fixed. If the organization has no place inside it to absorb changed terms, the negotiation document survives only as a copy.

What happens in the store is left as requests the agent sent. That is a different shape from a record of clicks a person made. A request has a calling principal, and the permissions it inherited have to travel with it. A store that keeps only click records and a store that keeps request records give different values in an audit.

## Finding One Flash of Light in a Photograph

An Anthropic in-house researcher found a flash of light in an Apollo 8 photograph taken on December 27, 1968, using the Claude Opus 5.6 model. According to the summary, the flash matches a known 3-megaton Chinese nuclear test. The basis for that call and the error range are unconfirmed. Since it is the case of a single in-house researcher, it is not an official verification, and further checking of the original photograph is reportedly needed.

What to read out of this case is the structure rather than the size of the find. Picking one flash out of a photograph from the last century is close to evidence that the work of pulling a specific signal out of a large input can be delegated to a model. In-house material has the same structure. Pulling one clause out of a pile of contracts, one exception out of a log, one defect out of equipment footage.

Not many organizations can send that material to an external API. Military footage, unpublished contracts, and unreleased designs carry the condition first: they do not leave the building. To run multimodal analysis on material like that, the location of the model and the path of the data have to be the first items in the design. That is why which equipment a flash was recorded on has to be asked before the ability to find the flash.

## Where Servers Live, and the Basis for the Data

Mexico overtook to become the number one supplier of AI servers to the US. Behind it is a surge in demand for AI infrastructure. Concrete figures such as total value and volume are not in the summary, and the counting period and the statistical source are unconfirmed.

When the supply map is redrawn, the variables in infrastructure selection change. Which region's entity sets the tax and tariff terms, and through which route that region is secured, ends up reflected straight in the cost table. When volume piles into one place, supply risk piles into one place too.

In China the same question came up at another layer. The National Data Administration is preparing one rule. It points in the direction of supporting the use of legally obtained data for AI, and the headline says it pulls the adoption procedure forward on a fast track. It is still at the stage of planning the rule, and whether it takes effect is unconfirmed.

The logic of subtraction extends here down to the physical layer. Cutting circuits and cutting bits end up leading to the same question. What to keep and what to place outside, and who confirms the basis for that call.

Where the server sits and where the data is grounded do not stand apart. Depending on which region's rules apply, the same work can produce a different result, and that difference does not show up in a model's performance table. It is safer to write down the basis for what you keep before arguing about subtraction.

## What Is Left After Cutting

Paxis is ThakiCloud's Agent-Native Cloud, offered as the v1.1 GA product. This morning's seven items exposed the same gap at different layers. The layer that decides what to keep, the layer that decides what to remove, the layer that decides who gets access, the layer that decides where it sits.

Paxis lifts those four decisions up as first-class resources: Skills and Tools, Policies and Audit Logs. CostRouter, which handles per-task model selection, works by settling the answer to the question the 99.5 percent remainder throws, which circuit this task needs, at the policy stage rather than at execution time.

Agent execution happens inside an isolated sandbox. Integration with external systems goes through MCP connectors and the skill market. Autonomy is divided into steps from L0 to L3. In a sovereign or on-prem K8s environment you can keep the model and the data on premises. Whether the task is finding one flash of light in a photograph or deciding where to stand one server, the next decision stacks on top only if you can explain what you kept.

Subtraction is finally a matter of alignment. Whether the 99.5 percent experiment passes an official benchmark or fails to, the criteria for choosing have already tilted that way. The criterion for what you keep is closer to explainability than to cost cutting. Only an organization that can explain what it kept can stack the next decision, and one that cannot explains nothing and repeats the same ground. One question is left. Does our organization already know what it can remove?

## Sources

This post synthesizes the following news.

- HuggingNews, [Nvidia to Become Frontier AI Model Company and Compete With OpenAI, Google](https://huggingnews.com/ai/nvidia-to-become-frontier-ai-model-company-and-compete-with-openai-googl-e83fab36)
- HuggingNews, [Hugging Face Adds New Models to Local LLM Leaderboard and Fixes NemoChonk Scoring Bug](https://huggingnews.com/ai/hugging-face-adds-new-models-to-local-llm-leaderboard-and-fixes-nemochon-6b161a99)
- HuggingNews, [Claude AI Finds 3-Megaton Chinese Nuclear Test in 1968 Apollo 8 Photo](https://huggingnews.com/ai/claude-ai-finds-3-megaton-chinese-nuclear-test-in-1968-apollo-8-photo-cb33b366)
- HuggingNews, [Developer Cuts Up to 99.5% of Qwen4-35B Neurons to Build Specialist Models](https://huggingnews.com/ai/developer-cuts-up-to-995percent-of-qwen4-35b-neurons-to-build-specialist-2b5c778c)
- HuggingNews, [Amazon Negotiates Meta and OpenAI Agent Access After Naming Instinct First AI Partner](https://huggingnews.com/ai/amazon-negotiates-meta-and-openai-agent-access-after-naming-instinct-fir-ccfcf53a)
- HuggingNews, [China Fast-Tracks Rules for Legally Obtained AI Training Data](https://huggingnews.com/ai/china-fast-tracks-rules-for-legally-obtained-ai-training-data-5c376bf4)
- HuggingNews, [Mexico Overtakes Taiwan as Largest AI Server Supplier to US](https://huggingnews.com/ai/mexico-overtakes-taiwan-as-largest-ai-server-supplier-to-us-b1bae336)