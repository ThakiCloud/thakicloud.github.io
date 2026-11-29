---
title: "AI Writes the Manuscript, Humans Do the Proofreading"
lang: en
excerpt: "The share of DeepMind production code changes written at least 75% by AI jumped from 44.3% to 91.3% in five months. Yet 88% of that same code is still steered by humans. In the gap between authorship and direction lies the governance question of the AI self-improvement era."
seo_title: "The Paradox of Gemini's 91.3% and 88% | Code AI Wrote, Proofreading Humans Do"
seo_description: "91.3% of DeepMind's code is written by AI, and 88% of the direction is by humans. In an era when four models ship in five weeks, today's news covers model selection and audit, and agent governance."
date: 2026-11-30
last_modified_at: 2026-11-30
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-self-improvement
  - agent-governance
  - gemini
  - aws-reinvent
  - audit-logging
  - enterprise-ai
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/ai-wrote-the-manuscript-humans-do-the-proofreading/"
---

91.3% and 88%.

At first they look like two numbers that do not sit well together. The 91.3% is the share of Google DeepMind production code changes written at least 75% by AI, as of September this year. In April it was 44.3%. The 88% means that roughly 88% of those same code changes still went through human engineers' direction, edits, and control. The source is the Gemini 4 Argon safety report that Google published alongside the model release, as summarized in Digital Today's Tech Insight column this week.

The surface news in the article is that AI got better. The more interesting story is in the gap between the two numbers: the machine writes the manuscript and the human does the proofreading. That is the picture AI self-improvement left in the last week of November. And note that these two figures appeared in a safety report, not a tech blog. It is a signal that once AI starts writing the code that runs AI, who wrote it becomes a safety question, not a productivity one.

## The Day the Model Became the Author

Google DeepMind CEO Koray Kavukoglu cited recursive self-improvement, RSI, as the core driver behind Gemini's recent performance leap and fast release cycle. The meaning of that phrase carries weight. Until now the story of model improvement was a human loop: a person built the pipeline, gathered the data, and tuned the hyperparameters. Now the author of the loop itself is changing. The model that improves a model is increasingly the model itself. AI writes the code that makes AI. When the code gets better, the model behind it gets better, and when the model gets better, the code gets better again. Performance gains start to compound like interest.

Here is why this is a turning point for the model development paradigm. Before, more data and bigger compute bought more performance. Now, writing the code that combines that data and assembles the pipeline better raises performance even with the same data and compute. And the one writing that code better is the model itself. The insight an enterprise can take from this is not about the model itself but that the rate of improvement of what runs on top of the model has outpaced the rate at which the organization can digest it.

The timeline is faster than most expected. From October 13 to November 18, four Gemini 4 models shipped back to back in five weeks: Argon, Carbon, Hydrogen, and Neon. A schedule that would once have been planned by the half-year is now packed into less than a month. Among them, Neon broke the daily usage records for the coding product Antigravity and the Gemini app. The share of code written end to end by AI with fewer than three human interventions rose from 7.5% to 11.9%.

The number to watch more closely has not arrived yet. Even if AI writes 91.3% of the code, humans set the direction for 88% of it. In between, roughly 12%, is code that AI wrote alone and no human has read. When the gap was small, one or two pairs of eyes could cover all the code. At the 91.3% mark, that is hard to do. The point where who actually read it becomes a management question, not a matter of courtesy, is now. When the author changes, the way of proofreading has to change too. That is why the safety report made this ratio a public metric.

## When Four Models Arrive in Five Weeks

Another signal hiding in the same report is the model lineup. Argon, Carbon, Hydrogen, Neon. Four names in five weeks. The world of models, where one generation came out a year, is becoming a weekly new-product display. Demand answers in kind. Neon's daily usage record is proof that users pick models by use case, not by generation name.

From an enterprise's view, this changes the problem. From picking the best model to which model to use for which task. Picture a typical enterprise service: a user request comes in, an agent decides, it calls tools, and it returns an answer. If the model that makes the judgment, the model that helps with execution, and the model that writes the summary are all different, then the service is a portfolio, not a single curve. Some tasks will need Argon-grade reasoning and some are fine with Neon. Run everything through one model and both cost and speed end up on someone else's curve.

This is where the release cycle matters. If models came out once a year, you could build the portfolio once and forget it. But a new name enters the candidate list every five weeks. It has been a few weeks since Neon already broke the daily usage record. In the meantime a faster and cheaper model can appear. Model selection, which once was a single project decision, is now an operational decision made on every request. And being an operational decision means it is repeated thousands of times a day. It is a problem of accumulation, not a one-time mistake.

This is the structural cause of the paradox. The more models that AI writes and consumes, the more the surface that humans must proofread widens rather than shrinks. The more tools in the kitchen, the harder the menu check gets. And what proofreading demands is not a good eye but a record: what was chosen, on what basis, and what result came out.

## The Same Question Has Already Arrived in Korea

In the last week of November, two scenes that ask the same question are unfolding.

The first is Las Vegas. AWS re:Invent 2026 runs from November 30 to December 4. Sixty thousand attend and there are more than 2,200 sessions. The attendance size alone is a number that reveals which topics the cloud industry's attention is moving toward. Of those, about 140 AI and machine learning sessions and about 90 new service sessions were scheduled. The direction presented in the year of the cloud's 20th anniversary is to redesign the cloud from human-centric to agent-centric. OpenAI CEO Sam Altman appears as a special guest on Matt Garman's keynote. Samsung, Hyundai, and LG U+ also unveil agent cases on the same stage. (Yonhap News, Financial Post) Samsung shows a supply chain agent that analyzes sales history and market trends to set demand plans and derive the basis for decisions. Hyundai presents an agent that controls in-vehicle functions by voice command and a system that analyzes and responds to customer feedback coming in across 17 languages. LG U+ introduces a case where, alongside cloud migration, it halved the conversion period for Java-based software. Not demos, but stories of agents actually working inside supply chains, vehicles, and software processes.

The second is a phone ringing in Korea. The AI phone agent Pickle crossed 400,000 MAU within 40 days of its domestic service. But SK Telecom, KT, LG U+, and Naver took a stance against answering AI proxy calls. (News1) The controversy started with the National Health Insurance Service's AI phone case, and after a reported misoperation of unauthorized Pickle calls in Japan, Pickle added three-tier permission subdivision and per-service fine-grained permission adjustment through two updates on November 20 and 26. The debate moved to the policy side. Umm Yeol, the director of the Ministry of Science and ICT, said that a legal definition of AI agents is needed, and Deputy Prime Minister Baek Kyung-hoon pointed out that there is not enough reflection for the agentic AI era.

The 400,000 MAU figure shows how fast users are already moving. In contrast, the suppliers' stance against it tells you that without a standard, you cannot move. Pickle's three-tier permission subdivision is the first attempt to fill that gap. But it is closer to a patch on the service side, and the answer for the whole industry is still blank.

In other words, the Las Vegas scene and the Korean phone are two directions of the same question. One, from the direction of deploying agents at scale, and the other, from the direction of agents acting on behalf of humans, meet the same sentence: when an agent acts, where does the responsibility for its outcome attach? And to be able to answer that question, where and how must the agent's actions be recorded?

## Responsibility Sits in the Proofreader's Seat

The paradox of this month's AI news in one line: the author is increasingly AI, and the one who is responsible is still human. The rise from 44.3% to 91.3% is a story about authorship, and the 88% is a story about direction. On the day the two become equal, the day the share of fully autonomous code catches up to the share of human direction, the governance question for the whole industry is finally born.

The lesson for an enterprise is not to wait for that day. Move the act of proofreading from a person to a system. To what level, from L0 to L3 autonomy, can an agent move? What policy gates must it pass before acting? What audit log does it leave after acting? Where is the isolated execution environment? And which model is picked for which task? These are not questions for after an accident. They are the preconditions for putting an agent into production.

This is exactly where ThakiCloud's Paxis stands. As the official product (v1.1 GA) of the agent-native cloud, Paxis designs Skills, Tools, Policies, and Audit Logs as first-class resources, not side features. Autonomy governance from L0 to L3, policy gates and audit logs, isolated sandbox execution, MCP connectors and a skill market, and per-task model selection via CostRouter run on top of sovereign and on-prem Kubernetes (ai-platform). The act of proofreading itself is not left in an individual's hands; the structure is one where the system leaves a record.

Looking twelve months out, the 12% gap, the share of code no one has proofread, will get larger. As it grows, the value of the system that leaves a record rises with it. The organization that moves proofreading to a system first raises agent autonomy and earns revenue, and the one that cannot will only increase the amount of paperwork. The direction of competition is set by that difference.

The model will keep writing the manuscript. Whether the manuscript is trustworthy is decided not by the machine's handwriting but by where the proofreading lives. Starting with the same model and the same chip, the organization that leaves a record and the one that does not arrive at different futures. 91.3% and 88%. The two numbers AI self-improvement left this month are demanding an answer now.

## References

This article was written by synthesizing the news below.

- Yonhap News, [The Era of AI Agents... Global Cloud Festival 'AWS re:Invent' Opens](https://www.yna.co.kr/view/AKR20261129009300017?input=1195m)
- Digital Today, [[Tech Insight] "Recent Gemini Performance Leap Is Thanks to AI Self-Improvement"](https://www.digitaltoday.co.kr/news/articleView.html?idxno=719031)
- Financial Post, [Samsung, Hyundai, LG U+ Reveal AI Innovation Cases at 'AWS re:Invent 2026'](https://www.financialpost.co.kr/news/articleView.html?idxno=303845)
- News1, ["We Do Not Answer AI Calls"... Permission and Responsibility Standards Debated Over the AI Assistant Controversy](https://www.news1.kr/it-science/internet-platform/6368883)
