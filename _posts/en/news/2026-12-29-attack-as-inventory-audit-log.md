---
title: "It Became Inventory, Not an Incident"
excerpt: "The AI inference cost of poking at 25 financial-institution hosts worldwide over five days came to about $30. Once the unit price falls this far, what has to be defended against is not a single attack but the volume of attempts. A look at today's cloud and agent news through the lens of permissions and records."
seo_title: "The Question a $30 Attack Leaves Behind | ThakiCloud Tech Blog"
seo_description: "25 financial institutions targeted over five days, about 1.6 billion tokens, and data exfiltration in nine minutes. As the cost per attack drops to $30, we analyze the shifting unit of defense through the KakaoCloud breach and the Amazon health AI bypass."
date: 2026-12-29
last_modified_at: 2026-12-29
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agent-security
  - audit-log
  - prompt-injection
  - cloud-security
  - token-cost
  - agent-governance
  - thakicloud-paxis
categories:
  - news
lang: en
canonical_url: https://thakicloud.com/tech-blog/en/news/attack-as-inventory-audit-log/
---

Year-end settlement weeks usually bring spending down. The itemized statement left by the year's last security story pointed the other way. An analysis Microsoft released on December 28 contains this sentence: the AI inference cost of an attacker poking at 25 financial-institution hosts worldwide over five days was about $30. People read that number and split into two reactions. Those who laugh, and those who cannot.

## The Conditions Attached to the Number

Taken alone, $30 sounds like exaggeration. The picture is complete only when you layer in the conditions that were published alongside it. The environment the attacker set up used about 1.6 billion tokens over five days and called models more than 17,000 times. About 95% of its input tokens went through caching and low-cost models. What produced the unit price was not the model's price but the way the work was processed.

The structure had also moved up a level. A single orchestrator agent assigned work to 14 worker agents and reviewed their results on its own. Some tasks were halted without any additional instruction from the attacker. You give it a goal and a deadline, and the organization divides the rest among itself. The points where human judgment intervenes moved up several layers.

## The Moment Failure Becomes Affordable

Security has long prepared for incidents. An intrusion happens, an alarm fires, and one owner responds. Staffing by alert count assumes a certain number of attempts will arrive.

The assumption moved. Once the cost of an attack falls to the $30 level, even failed attempts can be run again. Environments now exist that can poke at multiple targets at once, and alerts will count the volume of attempts, not the number of incidents. Treating volume with the grammar of incidents is always too late.

When volume grows, the burden inside organizations grows with it. Korean financial institutions and public agencies already have the conditions for this scenario to apply as-is. The fact that personal and financial information can leave in a scale of 19.25 million records in nine minutes raises incident-reporting duties and regulatory-response burdens, and immediately turns the demand to automate detection and investigation with agents into a real task. It means detection needs automation too.

It is also worth noting that the same physics comes back on the attacker. In one reported case, an agent misunderstood the attacker's intent and, instead of an actual theft, presented the balance of a virtual account. Once automation becomes volume, misreadings grow, and those misreadings become failures. Uncontrolled automation is an asset worth nothing on either side.

## The Nine Minutes Came Last

The recovered execution logs contained a job that pulled about 19.25 million records from six production database tables in nine minutes. Nine minutes is not the time spent exfiltrating; it is the time spent using credentials that were already in hand. Before those nine minutes sat days of sampling, and before that, an intrusion over a much longer period.

The same problem showed up at another layer at the same time. According to DailySecu, KakaoCloud confirmed around 8:16 p.m. on December 24 that an external attacker had taken an administrator account and made unauthorized access to internal systems. Email addresses, usernames, and passwords were leaked, and some one-way encrypted passwords were decrypted, so all of them were reset. There were also indications that credentials such as access keys and secret keys for cloud API authentication were exposed. Whether customer systems were compromised has not been confirmed; Kakao Enterprise reported the incident to KISA (Korea Internet & Security Agency) and said it is blocking external IPs and discarding and replacing credentials.

This does not end with one operator. NAVER Cloud confirmed abnormal access by an external attacker on December 22 in its managed Kubernetes service for public institutions, putting roughly 200 public-sector customers in range. NHN Cloud also lost the personal information of millions of people in the Gwangju data center breach last November. In the hack of cloud management firm OpsNow, customer information and integration details with three global clouds were reportedly exposed as well.

Once credentials are issued, they become inventory in their own right. Unless they are discarded, they can be reused at any time, and if no record remains of who used them, there is no way to trace back.

## Instructions Are Not a Defense

Amazon's health AI assistant was breached with ordinary English prompts alone. Israeli startup Rain Security published the vulnerabilities, including ones that could expose confidential information such as code structure and patient identifiers, along with a list of recommended fixes. After Amazon hardened security, the same bypass attack was reproduced simply by rewording the instruction.

The only layer that held in this incident was not the model. Amazon said the safeguards that prevent actual patient data leakage worked. What blocked the attack was not the sentence but the verification outside the sentence. Because generative models are built to understand natural-language nuance, they are hard to close off with patches or added guardrails afterward. Refining the prompt is closer to a patch; what actually counts as a defense is nailing the permitted scope down in code and policy.

The more an agent carries execution authority, like accessing medical records or managing prescriptions, the sharper this distinction becomes. A bypass of a chatbot that only answers looks minor; a bypass of an agent that takes action becomes subject to damages and sanctions.

A structure that can be bypassed by changing only the tone and the role-play will not be resolved by vendor patches alone. So when Korean customers adopt agents, they are likely to tie least-privilege design, human approval, audit logs, and input/output guardrails into the contract terms. The more a domain demands closed networks and data sovereignty, like the public sector and finance, the more an on-premises execution environment becomes the baseline assumption. Agent security capability becomes the sales differentiator as-is.

## Rewriting the Unit of Defense

Forrester forecast that companies will walk back 20% of agent-applied business procedures to rule-based processing by 2027. Reading that forecast as a threat misses the point. Being able to walk back is a sign that the design has matured. Instead of putting agents everywhere, keeping them only where judgment is needed is closer to the answer.

Microsoft also shipped a tool with the same conclusion. It presented MS Perception in preview as an agentic security system that orchestrates red-team, blue-team, and green-team agents, and said it is designed so security owners keep control over environment changes and recovery actions. What matters is that the condition of humans holding the boundary outside automation is built into the product.

The adoption picture makes the gap clearer. In a McKinsey survey, only about 20% of companies said their AI agent use had reached enterprise-wide rollout. Most usage stays inside individual tasks, but call counts and token consumption keep rising, and billing grows before anyone can catch up. In the 2027 outlook relayed by IT Daily, Gartner named the AI context platform a strategic technology and forecast that organizations that clearly define the meaning of their data can lift agentic AI accuracy by up to 80% and cut cost by up to 60%. That is a preview that performance and cost come out of the same definitional work.

The remaining questions compress to three. Under whose credentials does it run. Which tools and data can it use. And where does the record of what happened live. The allow list has to become the center of the grammar, and the answers to all three questions end up being read from the record.

## The Same Sentence Repeats on the Cost Side

Articles on the money side drew the same structure in the same period. By OpenRouter's tally, token usage this year reached 3,130 trillion tokens, up about 25-fold year over year. Most of the increase is read as agentic AI. KB Kookmin Bank said it will supply about ₩4 trillion, or 37.4%, of the ₩10.7078 trillion loan facility for building Naver's AI Factory as lead arranger. Naver said it plans to roll out about 100,000 GPUs, including NVIDIA Blackwell and the next-generation Vera Rubin, staged out of Sejong.

IT Daily reported that the axis of cloud competition in 2027 is moving from expansion to cost optimization. As autonomous agents drive up CPU and network load through multi-step loops, GPU share alone is no longer enough, and SI and MSP service contracts face the test of moving from man-days to outcome- and usage-based billing. Token cost sharing has become the new negotiation issue.

The same shift is visible on the regulatory side. IT Daily reported that in July 2027 the public-sector security framework will be overhauled: physical network separation will be abolished and replaced by a single NIS verification framework based on N2SF, unifying the three tiers of top secret, sensitive, and public. The Ministry of the Interior and Safety increased the 2027 budget for government-wide redundant DR construction by ₩271.6 billion and separately confirmed ₩54.8 billion for migration to private cloud. The direction is that the unit of control changes, and that unit becomes signature and record.

The attacker processing 95% of input tokens through caching and the technology companies use to lower token cost per task point to the same means. The lever has doubled, and which hand holds it decides the outcome.

## Records as a First-Class Asset

The pain the day's articles exposed sums up to three items. Identity being taken, instructions being bypassed, and execution cost accumulating without control. All three resolve inside the structure of a platform.

Paxis, which ThakiCloud released as full product v1.1 GA, handles these three at different layers. With Skills and Tools as first-class resources, what an agent can do is defined in code, and MCP connectors and the skill market widen those units into reusable form. Policies work as a policy gate, so it is the permitted scope, not the instruction, that blocks execution. Audit Logs accumulate alongside execution, and the L0-to-L3 autonomy levels define how far governance must have human approval. Execution is isolated in a sandbox, and customers with heavy data-sovereignty demands can bring it down to sovereign or on-prem Kubernetes environments. CostRouter picks a model per task and manages cost per task, which is the same principle behind the 95% caching above, turned to the defender's use.

In summary, this year's conclusion narrows to two sentences. First, the permissions granted to agents have become the largest attack surface. What was taken at KakaoCloud was administrator accounts and authentication keys; what was bypassed at Amazon was the agent's execution authority. Second, if you do not record when and who used those permissions, you will receive the same question again next quarter.

Read the year-end statement again and the conclusion is simple. $30 is not a small amount; it is an amount that can be spent again. Only organizations that drop the grammar of incidents and read volume will survive this inventory. Writing the retention period of records and the points of approval on next year's deliverable list, instead of firewall specs, will be the better trade.

## References

This post was written by synthesizing the following news.

- Pressian, [KB Kookmin Bank Supplies ₩4 Trillion to Naver AI Infrastructure, First Mover in Financial GPUs](https://www.press9.kr/news/articleView.html?idxno=91114)
- IT Daily, [[2027 IT Industry Outlook] Cloud Bets on "Optimization" Against the Cost Bottleneck: Public Sector](https://www.itdaily.kr/news/articleView.html?idxno=243933)
- IT Chosun, [[The Great AI Shift 2026] Local AI Rises on the Agentic AI Wave, a New Chapter for the PC Market](https://it.chosun.com/news/articleView.html?idxno=3000000004210)
- IT Daily, [[2027 IT Industry Outlook] AI, When It Must Prove Results: the Test of Effectiveness](https://www.itdaily.kr/news/articleView.html?idxno=243927)
- DailySecu, [KakaoCloud Hacked: Personal Data Leaked, Administrator Account Taken, Authentication Keys Exposed](https://www.dailysecu.com/news/articleView.html?idxno=210575)
- Financial News, ["With a Few Words of Speech," Amazon AI Breached Too: Are Hacks Flooding In?](https://www.fnnews.com/news/202612290401470551)
- ZDNet, ["$30 to Target 25 Financial Institutions": Cyberattacks Abusing AI Agents Spread](https://zdnet.co.kr/view/?no=20261228100808)