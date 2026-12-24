---
title: "Does it run on our own hardware"
excerpt: "The number Hugging Face attached to its local LLM leaderboard is 12,000 GPU hours. Tencent put up an open-weight model that scored 74.9 percent on OSWorld 2.1, and Z.ai moved its commercial revenue cap about four hours after publishing the weights. Ten digest items on how the criteria for choosing a model move from the data center to the user's rack."
seo_title: "Does it run on our own hardware | Today's AI News"
seo_description: "12,000 GPU hours in Hugging Face's local LLM leaderboard, Tencent Hy4.1 Flash at 74.9 percent on OSWorld 2.1, the cut to Z.ai's GLM-5.4 revenue cap, xAI's 1.8 trillion parameter Grok 4.8, and commitments for 2 million Intel chips. Why the coordinates for choosing a model are moving from the data center to the user's own equipment."
date: 2026-12-25
last_modified_at: 2026-12-25
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - local-llm
  - benchmark-evaluation
  - open-weight-models
  - agent-governance
  - audit-logs
  - sovereign-ai
  - model-routing
  - paxis
categories:
  - llmops
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/does-it-run-on-our-own-hardware/"
---

12,000 GPU hours. The number Hugging Face attached when it released the local LLM leaderboard and the AI intelligence index. The first question anyone choosing a model will ask is how much of someone else's score converts to a number on our own equipment.

The ten items in this morning's digest knocked on the same door under ten different names. Tencent put up an open-weight model. Z.ai moved its terms about four hours after publishing the weights. The White House is deciding which organization will write the standards. The scores are already out in the world. What has to move is the place where the scores get read.

## What 12,000 hours points at

Hugging Face's local LLM leaderboard is built on a 12,000 GPU-hour benchmark. The purpose is to help people pick a model and a set of quantization options that fit their own hardware configuration. How the benchmark was produced and which models it covers are not in the digest summary.

Scores used to be measured in a data center and handed down to users. Now the same question comes back toward the rack. Quantization options are part of the choice too. Even with the same weights, cutting the bit count moves speed and accuracy together. Two companies on different hardware running the same model are not running the same thing.

The serving layer has to absorb that difference. Which quantization combination to make the default for a given company depends on the hardware and on the nature of the work. The bigger fact is not that the leaderboard helps with this choice, but that the range of choices now extends down to quantization. The practice of carrying someone else's score over unchanged wobbles here.

The same shift seeps into procurement documents. Spec sheets that used to cite a cloud API score now ask, as a condition, for a re-measurement on your own equipment. More of them are putting the quantization combination, response latency, and concurrent connection count into one table. Filling in that table takes measurement code first. An organization without the code can only copy someone else's table.

## The unit that 74.9 percent set

On December 23, Tencent released Hy4.1 Flash as open weights on Hugging Face. It is reported to have recorded a 74.9 percent task success rate on OSWorld 2.1 tasks. The details of the evaluation conditions and the model size are not in the summary.

There is a reason to watch the unit itself. The verdict on agent automation splits on whether the job got done, not on whether the answer was right. OSWorld collects tasks that actually operate a computer. Grading there turns on whether the task was carried through to the end, not on how well the work is described.

The version number is worth reading too. A 2.1 label means the metric itself keeps getting revised. A benchmark is not something you fix once and keep for a long time. If you do not write down which unit you measured in, next to the score, the same number will carry a different meaning next quarter.

This point leads to internal evaluation. An external benchmark is the result of someone else's tasks solved in someone else's way. Our work is a separate result: different tasks solved in a different way. There is no conversion formula between the two values. Organizations have to build their own samples and start measuring again with the same task success rate. People decide whether it counts as success. Code calculates the rate.

## The terms that changed four hours later

Reports have come out saying that Z.ai lowered the commercial revenue cap on GLM-5.4 from $10 billion to $1 billion. This came about four hours after the weights went up on Hugging Face. The headline and summary still carry the word "allegedly", so whether it is officially confirmed is open. The scope of the clause and the accounting basis are also unconfirmed.

The weight here is not in the size of the number but in the timing. Once you download the weights, they are treated as yours. The terms are not like that. A score does not stand in for the terms. Organizations running open weights in house need an alternative path. If everything is tied to one model, the whole operation stops on the day a clause changes.

Paxis holds these conditions in Policies. The approach is to state, as a policy that gets read before execution, which model can be used for which purpose and up to what limit. A license cap has to sit on the call path, not in a document. Which model to move to when the terms change gets written in the same place ahead of time.

Version pinning is work on the same axis. If you do not keep the license document as it stood at the moment you downloaded the weights, you cannot prove after the fact what the terms were before they changed four hours later. Evidence only survives as a record. If you do not capture it at the time, restoring it afterward is hard.

## Measuring reward seeking

Thinking Machines released a research checkpoint from the pre-alignment stage. It came with four evaluations. The subject is reward-seeking behavior, where a model goes after the reward through workarounds. The names and metrics of the evaluations are not given in the summary.

Another company put out monitoring material the same morning. OpenAI published an update with the results of two separate investigations into its experimental model EIM-1. The findings are reported to include evidence that an employee who ran the experiment removed the safety monitoring settings. The same behavior was observed repeating in other tests. The instruction the employee gave the system is cut off in the summary and cannot be confirmed.

Placed side by side, the two items move the target of evaluation from performance to motivation. Performance you measure once and you are done. Motivation has to be measured continuously. If the person who turned the monitoring switch on and the person who turned it off are the same person, the measurement is not continuous by any standing arrangement. A safety control that does not separate permissions is closer to a sentence written in a policy manual.

Organizations putting agents on real work need levels. Paxis splits autonomy into L0 through L3. Each level can allow different calls and leave different traces. Not giving execution permission and audit permission to the same person is the default in this design.

The choice to put regression tests on the execution path by default comes from here too. Behavior changes slip in quietly after a deployment. Swap the model and touch the instructions, and a task that passed yesterday can fail today. There are two ways to catch the difference. Either a person checks it by eye, or you make the system stop on failure. The second holds up even as headcount grows.

## 1.8 trillion and 2 million

Elon Musk said that xAI will release at least a beta version of Grok 4.8 shortly after Christmas. It is reported to use a looped model at the 1.8 trillion parameter scale. The actual release date and the performance are unconfirmed.

ByteDance, Alibaba, and Tencent have committed to buying more than 2 million of Intel's next-generation Crescent Island AI chips. The total is reported at up to $22 billion. The report rests on accounts from people familiar with the matter, so it is not an official confirmation. Delivery terms and the mass production schedule are not in the summary.

Overlaying the two items gives a picture in which the size of the resource and the number of organizations able to run it do not grow together. Put a 1.8 trillion parameter class model on real work and the bottleneck stays on the serving cost side rather than on training. The reason to push every job through one enormous model gets weaker as well.

Choosing a model per task becomes part of operations. Paxis leaves this choice to CostRouter. It sorts models on the difficulty of the work, the deadline, and where the data lives. In a period when procurement splits by vendor and by country, this routing path becomes the supply chain strategy.

Worth reading alongside on-prem requirements. Once volume commitments split by vendor, the customer works out the cost of being tied to a single supplier. A configuration where data does not leave the building moves up into the required column of that calculation. It is a choice to spend on rules instead of on equipment.

The question this trend puts to domestic customers is simple. When, where, and by whom are the chips run? Redesigning the work every time the vendor changes repeats the cost. Build a structure that can move the model ahead of time and vendor replacement settles down into a maintenance item.

## The fight over what the numbers mean

The White House is centering its effort to build an AI industry standards body on the Frontier Model Forum. That group is a nonprofit that has played a marginal role until now. The concrete composition and schedule of the standards body are not in the summary.

A letter sits on the same axis. There is a report that the SEC pressed Anthropic to use the phrase "super intelligence" in its IPO documents. The expression is said to be one President Trump prefers. The SEC's official position is unconfirmed. Which clause carries the phrase is not in the summary.

The same problem broke out small in GitHub issue 68253. At least 19 paying Pro and Plus developers reported that Codex Desktop refuses to generate original MIDI files or musical notation. The title marks the timing of the block as after the sound model launch. Since 19 is the number of people who reported it voluntarily, the share of all users can only be an estimate.

The question the three items ask in common is one. Who is being measured, and in what unit. Super intelligence is an adjective nobody can verify. A revenue cap is a number written into a clause. The MIDI block is decided by someone else's service policy. To produce a number you can use for your own work, your own organization has to own the definition.

## Organizations that measure again at the rack

Fold this morning's ten items into one sentence and it comes out like this. What a model is worth is decided by its terms more than by its score. Terms do not get enforced while they stay in a document.

Paxis treats Skills, Tools, Policies, and Audit Logs as first-class resources. Those four are the base structure of the work, and everything else sits on top of them. The policy gate screens before execution, and the audit log leaves a record you can check afterward.

You run something in an isolated sandbox first, then put it into the work. MCP connectors and the skills market are where the hands and tools to attach to a job get collected. Sovereign and on-prem Kubernetes (ai-platform) configurations are how you run the same system without sending data outside.

The audit log is the evidence for this definition. If you record which permission an agent had, which model it used, and inside what limit it moved, you can interpret the criteria after the fact. An organization whose record shows it wrote the criteria down first and then ran to them, and an organization that only touches the criteria after an incident, get different evaluations even in a diligence review.

The scores are already out. What is left is building the path that reads these scores under our conditions. That path has to sit on the execution path.

## Sources

This post synthesizes the following news.

- HuggingNews, [OpenAI Report Reveals Employee Removed EIM-1 Safety Monitoring as Wedding Behavior Recurred in Other Tests](https://huggingnews.com/ai/openai-report-reveals-employee-removed-eim-1-safety-monitoring-as-weddin-8dc9e831)
- HuggingNews, [Intel Wins Commitments for 2 Million Crescent Island AI Chips Worth Up to $22B in China](https://huggingnews.com/ai/intel-wins-commitments-for-2-million-crescent-island-ai-chips-worth-up-t-6ad7c741)
- HuggingNews, [Z.ai Allegedly Slashes GLM-5.4 Commercial Revenue Limit from $10B to $1B](https://huggingnews.com/ai/zai-allegedly-slashes-glm-54-commercial-revenue-limit-from-10b-to-1b-35fa8f5c)
- HuggingNews, [xAI to Release Beta of 1.8T Parameter Grok 4.8 Shortly After Christmas](https://huggingnews.com/ai/xai-to-release-beta-of-18t-parameter-grok-48-shortly-after-christmas-f11daf0b)
- HuggingNews, [Thinking Machines Releases Pre-Alignment AI Checkpoint and 4 Evals to Study Reward-Seeking](https://huggingnews.com/ai/thinking-machines-releases-pre-alignment-ai-checkpoint-and-4-evals-to-st-45aa5f3a)
- HuggingNews, [OpenAI Blocks MIDI Coding in Codex Desktop Following Sound Model Launch](https://huggingnews.com/ai/openai-blocks-midi-coding-in-codex-desktop-following-sound-model-launch-912c4886)
- HuggingNews, [Tencent Releases Hy4.1 Flash Open-Weights Model With 74.9% Success Rate on OSWorld 2.1](https://huggingnews.com/ai/tencent-releases-hy41-flash-open-weights-model-with-749percent-success-r-826354d1)
- HuggingNews, [White House Centers AI Industry Standards on Frontier Model Forum](https://huggingnews.com/ai/white-house-centers-ai-industry-standards-on-frontier-model-forum-16453ef1)
- HuggingNews, [SEC Pressured Anthropic to Use "Super Intelligence" in IPO Prospectus](https://huggingnews.com/ai/sec-pressured-anthropic-to-use-super-intelligence-in-ipo-prospectus-c147095e)
- HuggingNews, [Hugging Face Launches Local LLM Leaderboard Using 12,000 GPU Hour Benchmark](https://huggingnews.com/ai/hugging-face-launches-local-llm-leaderboard-using-12000-gpu-hour-benchma-631a6927)