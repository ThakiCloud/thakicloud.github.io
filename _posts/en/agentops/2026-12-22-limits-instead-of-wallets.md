---
title: "Give Limits, Not Wallets"
lang: en
excerpt: "82% of consumers said they will not hand financial transactions to AI, and on the same day a single agent task carried a price tag of 20 credits. On a morning where trust and cost turn on design rather than performance, here is why limits deserve to be a first-class resource."
seo_title: "Give Limits, Not Wallets | ThakiCloud Tech Blog"
seo_description: "Only 4% would hand financial transactions to AI, and 36% trust automatic payment. Salesforce charges 20 credits per task, Microsoft force-throttles at 125%, and a Korean breach leaked data on 67,000 people. Why the cost and trust of agents get decided in design, read through the Paxis lens."
date: 2026-12-22
last_modified_at: 2026-12-22
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-agent
  - agent-governance
  - agent-cost
  - audit-logs
  - policy-gate
  - human-in-the-loop
  - thakicloud-paxis
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/limits-instead-of-wallets/"
---

The two sharpest numbers this morning were 4% and 20 credits. They look unrelated, but they point at opposite ends of the same question. What can you hand to an agent? In a survey from the FINRA-affiliated Investor Education Foundation, reported by MTN, 82% of US adults said they are unwilling or only slightly willing to let AI handle financial transactions such as payments and transfers. Only 4% said they were very willing. On the same morning, the pricing sheet WikiLeaks Korea covered had a single agent task tagged at 20 credits. The moment an agent starts making payments on a person's behalf, a technical question becomes a question about authority. It is a morning where one question lands on both consumer reluctance and a platform price list at the same time.

## What Refusal Actually Looks Like

Splitting the answers into two layers changes the picture. In an Okta survey, 78% of respondents said they trust an AI agent to find the best purchase terms, but only 36% trusted it to process a payment automatically without confirmation. 76% felt uneasy about sharing personal financial information, and that figure rose to 90% among respondents aged 55 and older. Concern about identity theft came in at 72%. The line these numbers draw is clear. Finding terms is work you can hand over. Unconfirmed payment is not. The respondents had already sorted the work into two categories before they answered.

Whenever the answer comes out as "hand the company card to a new hire whole," the discussion stops. The move is not to block the card but to write down a limit and leave a receipt. Agent commerce is moving faster than that distinction. Naver launched its AI agent Bund and connected it to its own shopping, reservation, and payment services. Kakao said Kanana Business Connector will cover consultation, recommendation, ordering, and payment. Meta partnered with KakaoPay to add payment to Mues. What is worth watching is where the control sits. Naver and Meta put final approval at the payment step, and Kakao applies biometric authentication. All three stepped back from full automation and left the spot where a human stands on the design diagram. What consumers want is not competence but execution that can be reversed. In Korea, as reports of personal data leaks from AI services keep repeating, control designs such as final approval and biometric authentication are named as preconditions for domestic platforms to adopt these systems.

## The 20-Credit Price Tag

The unit of billing is quietly shifting on the cost side too. According to the account WikiLeaks Korea covered, Salesforce Agentforce leads with a flex credits system priced at $500 for 100,000 credits and bills one agent task as 20 credits, roughly 10 cents. Microsoft Copilot Studio split the tiers more bluntly: 2 credits for a generative answer, 5 credits for an agent task, and 10 credits for an answer built on graph data. Inside one platform, talking and executing now cost different amounts.

The actual budget splits depending on that choice. A simulation VentureBeat presented, based on 20,000 tasks a month, put a simply designed agent at $4,000 and an agent with many tool calls at $10,000. Over a year that is $48,000 against $120,000, a 2.5x gap. The variables that decide the budget, things like tool calls, retries, and default use of reasoning models, live in the design review rather than the negotiation table. Lowering the credit unit price does not reduce the number of calls.

## Where It Cuts Off at 125%

Once per-task billing hardens into a structure, the character of the operational risk changes too. Microsoft's documentation states that a forced throttling measure applies once usage reaches 125% of the prepaid capacity. That means work stops not because overage charges are being billed but because the service itself can quietly cut off. In Korea, LG Uplus announcing a push into the enterprise market on the strength of cutting agent costs by 90% through token optimization is a position aimed squarely at this axis.

The reason cost grows structurally is in the OpenRouter report ZDNet Korea covered. Agents went from 19% of total token usage last December to 79% this November, and on February 6 daily usage passed people for the first time. The average token count per agent request is 86,200, about 24 times the 3,500 for a person. As the consuming party moved from people to machines, the unit of budget management broke down from months to individual calls. Where to cut off that broken-down spend is decided less by the contract than by the platform's default setting.

In a structure like this, the location of budget responsibility also has to be settled. The analysis WikiLeaks Korea covered recommends measuring billable actions per request and naming an owner from the review stage onward, in the areas where usage concentrates most, such as contact centers. An unmeasured agent does not blow up in one large incident. It seeps into the ledger as an unnamed expense.

## The Model Side: Frozen Prices and Thicker Controls

The frontier labs have answers on two axes. Lower the unit price, and thicken the controls. According to Newspim, Anthropic froze API pricing when it released Opus 5.6 and Sonnet 5.6. Opus 5.6 is $4 per million input tokens and $20 for output, and Sonnet 5.6 is $2 and $10 respectively, the same as 5.5. The company said enterprise task automation scores moved from 27% on the previous model to 63%, more than double, and it also tightened safeguards such as preventing misuse for cryptanalysis and restricting large-scale pretraining research on language models.

The OpenAI side, as Asia Economy reported, runs a strategy of narrowing who gets the product. The first model in the unreleased model program Voyager, GPT-Ada, specialized in semiconductor design and video game development, and a SemiAnalysis test was cited as showing that hardware costs for the same work could fall from $100 million to as low as $28 million. Performance, unit price, and the control that draws the boundary of who gets access are sold as one bundle. Both companies are preparing for or pursuing an IPO, which raises the pressure to prove revenue, and that also explains the strategy. Billing experiments come attached. OpenAI is reported to be exploring usage fees, performance-based revenue sharing, and ROI-aligned billing. To charge based on performance, you have to prove after the fact what the performance was, and that proof comes out of execution records. In the end, per-task audit trail is what sits behind the ROI billing discussion.

But this is the limit inside the model. The limit a company has to place on its own work only survives if it is written down separately.

## Where Privilege Changes Hands in Three Hours

What happens when the limit is left blank is shown by the case E-Daily reported. Artex, an open-source AI attack simulation agent platform that the Chinese security firm ThreatBook published on GitHub in July, was abused in a chain of hacking incidents across Korean financial firms from late September into early October, leading to personal data leaks affecting about 67,000 people. CrowdStrike confirmed that the attackers mainly used DeepSeek models while also combining several models and coding agents. An FBI alert on December 13 counted more than 1,600 exposed Artex execution environments on the internet, and said some intrusion cases seized high system privileges in under three hours from the start of the attack. Attacks using AI went from 5 cases in July to 457 in November, a 91.4x increase over four months. Once a tool that compresses days of expert work into hours circulates as open source, the pattern locks in. Defenders have to block everything, and attackers only need to succeed once.

On the other side, principles are being left in documents. According to AI Times, the UK Ministry of Defence announced on December 20 the build-out of Valerian, a system for storing, sharing, and analyzing sensitive military data, and will spend £100 million through its rapid AI adoption task force. The conditions attached are that each country keeps control over its data and that continuous human oversight is the principle. Continuous oversight is close to another name for a human approval gate.

## Building Limits as a First-Class Resource

The cases above fold into one sentence. Tie down authority and budget before execution, and be able to retrace it after. ThakiCloud's agent-native cloud, Paxis, treats those two as first-class resources rather than add-ons. Policies and Audit Logs are that axis, and Skills and Tools are the unit of work. Autonomy is managed in levels from L0 to L3, a policy gate enforces the approval point, and every execution is left in the audit log. Agents move only inside an isolated sandbox, external systems connect through MCP connectors, and CostRouter decides which model to use for each task. What an organization that hesitates to hand over a wallet whole needs is not proof of capability but a record that can be reversed. This is also why sovereign and on-prem Kubernetes deployments are possible. For example, if you let an approval-proxying agent run only at the L1 level, block policy-violating attempts in the isolated sandbox, and leave them in the audit log, you can manage cost and trust on the same screen. The narrower the reuse unit in the skill market, the fewer calls there are in the first place, so budget reduction and audit requirements converge on the same design decision.

## Finance Is Writing the Answer First

The side of the Korean market holding this question first is finance. According to Consumer News, KB Financial Group is moving ahead with NPU adoption in a joint group GPU farm project involving 9 affiliates, and Kookmin Bank is pushing to deploy an agent that raises customer profitability. Chairman Lee Jae-geun said the plan goes beyond task automation tools to redesigning the way of working itself around AI, and people with experience adopting AI agents are also mentioned as candidates for group company supply. By the time you move to agents that directly create profit or loss, performance measurement and audit systems have long been a precondition. As ZDNet Korea reported, along with enforcement of the AI Basic Act, discussions of institutional measures such as mandating rules for high-impact AI are expected to be organized into a comprehensive response plan in the first quarter of next year, so security and audit requirements are likely to become standard for Korean companies soon. The same report also noted that Woori Bank deployed the first enterprise-wide AI agent in Korean finance and that the five largest banks are expanding competition in AI services. This is a moment where companies building their own compute assets and companies deploying agents across the whole firm are both growing.

## The Company That Gives a Limit Instead of a Card

Today's news collapses into one sentence. Agents are competent enough, and the remaining bottleneck is the design of trust and cost. Consumers trust 4% of them. In the simulation, the bill for the same agent varied by 2.5x. And privilege changes hands in three hours. The device that handles all three at once is not price negotiation but limit design. Only organizations that write down the range an agent may use instead of handing over payment wholesale, have a human approve any attempt to cross that line, and keep every record, will hand real transactions to agents. The company that writes the limit down first will become the regular customer of the agent era.

## References

This post synthesizes the news items below.

- AI Times, [UK and Ukraine Build Sovereign AI Infrastructure for Defense... Securing Military Data Sovereignty](https://www.aitimes.kr/news/articleView.html?idxno=43348)
- MTN, ["You Can't Hand Your Wallet to an AI Secretary"... A 'Barrier' to Expanding the Agent Market](https://news.mtn.co.kr/article/2026122111472198137)
- ZDNet Korea, [AI Gets AI to Do the Work... The Agent Supremacy War Begins in Earnest](https://zdnet.co.kr/view/?no=20261218110403)
- WikiLeaks Korea, [[AI Prism] Same Agent, Same Answer, Big Difference in Cost? The Hidden Variables in AI Agent Budgets](https://www.wikileaks-kr.org/news/articleView.html?idxno=196717)
- Consumer News, [The Lee Jae-geun KB Financial Aims to Convert All Affiliates to an 'AI Leading Platform'... Pushing to Build Its Own AI System](https://www.consumernews.co.kr/news/articleView.html?idxno=770856)
- Asia Economy, [Anthropic and OpenAI Play Their Enterprise AI Cards... Going All Out on Profitability](https://view.asiae.co.kr/article/2026122207572437156)
- Newspim, [Anthropic Releases 'Claude 5.6' Models With Tightened Security and Safeguards](https://www.newspim.com/news/view/20261222000038)
- E-Daily, ["Trying to Catch Hackers, Ended Up in Hackers' Hands"... Korean Financial Sector Hands Data on 67,000 People to AI 'Artex'](https://www.edaily.co.kr/News/Read?newsId=01846646645681144&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article)