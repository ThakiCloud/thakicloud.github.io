---
title: "This Morning, the Meaning of 'Ownership' Changed Three Times"
excerpt: "Nvidia no longer sells chips; it retains ownership. The neocloud building data centers stopped construction under the weight of debt. In an era of rented infrastructure, what a company fully owns is the execution layer."
seo_title: "Nvidia shifts to ownership-retaining supply, Nscale halts construction. Ownership of AI infrastructure is being redrawn"
seo_description: "From Jensen Huang's 'regret that they were smuggled out' statement to neocloud Nscale's data center construction halt and the infrastructure limits set by water and power. Read why companies should own the execution layer, in this morning's signals."
date: 2026-12-11
last_modified_at: 2026-12-12
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agentops
  - paxis
  - enterprise-ai
  - thakicloud
categories:
  - news
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/who-owns-ai-infrastructure/"
---

"We regret that they were smuggled out." According to the E-Daily, that is the sentence Nvidia CEO Jensen Huang effectively used to admit that his company's AI chips had been smuggled into China. It was a statement issued ahead of his testimony before the House Information Committee, but the part that opens your eyes is not the smuggling itself. It is what he did to stop it. The background has its own story: the US Department of Justice had been suspicious of a Singapore company, Megaspeed, for its links to chip smugglers. Nvidia's statement, the neocloud's construction halt, the water and power debate over data centers, the downsizing of domestic models. Put this morning's AI infrastructure news on one table, and a single thread runs underneath it all. It is a story in which the meaning of the word "ownership" changed three times.

![Four layers of infrastructure: only the top one is fully owned](/assets/images/who-owns-ai-infrastructure-hero.webp)
*A visual metaphor for the article's key idea. The layers of ownership, from the bottom up: cracked stone with streams of water and currents, frosted glass with hairline cracks, an amber slab held by thin cables, and one solid slab glowing gold. Everything below the top is rented, conditional, or being re-evaluated.*

## Chips are no longer sold, they are "held in custody"

The same report says Nvidia has fundamentally changed how it supplies AI chips to overseas "regional clouds". It no longer sells chips. It provides only complete systems, and ownership stays with Nvidia to the end. Regular on-site inspections come with it. Regional cloud operators must disclose their end users to Nvidia and, where necessary, obtain approval from the US Department of Commerce. The latest chip, Vera Rubin, is supplied only this way.

This was not a sudden decision. On the 30th of last month (local time), Nvidia had already officially announced an expansion of its national security and export control compliance program, and it is pushing overseas neocloud customers to mandatorily use the GPU tracking software "Fleet Intelligence" and to appoint a chief compliance officer. Nvidia's supply chain has reportedly already halted shipments of AI servers to Singapore, Malaysia, Thailand, and Indonesia. The act of "buying chips" is turning into the act of "getting permission to use chips". On-site inspection means Nvidia itself, not the cloud operator, directly verifies where the chips actually run.

Bloomberg's analysis is colder. Depending on how the scope of "regional cloud" is defined, neoclouds such as CoreWeave and Nebius are likely to struggle to secure cutting-edge chips, and the gap with hyperscalers like Amazon, Microsoft, and Google may widen instead. The rollout speed in Asia and the Middle East, the markets Nvidia has been pursuing with its "sovereign AI" push, may also slow. Domestic neocloud and GPUaaS operators, too, have reached the point where they must bake compliance demands such as tracking software and on-site inspections into product design and pricing in advance. The era when top chips arrived at data centers along with the word "sale" is over. Now chips arrive with the word "condition".

## The "owner" of a data center sits on top of debt

The second ownership story happens on the buyer's side. According to Money Today, UK neocloud Nscale has halted construction of its key hub, the "Monarch" data center in West Virginia, US, due to a funding crunch, and has set a goal to resume in the first quarter of next year. Neoclouds are a business of securing large quantities of Nvidia chips and renting out compute capacity. Nscale applied for a Nasdaq listing at a $30 billion valuation, based on $3.36 billion of Nvidia convertible debt and a total contract size of $103 billion (of which $45 billion with Anthropic). That was the price of pre-ordering GPUs and equipment in bulk with debt that could not be canceled. Debt had grown 40-fold in three months to $5.5 billion. Revenue for January to September was $307.5 million, and the net loss was $1.69 billion. Doubts about the profitability of AI investment and a tech stock sell-off pushed the listing to next year.

Even the anchor contract is conditional. The 460MW compute lease agreement with Anthropic is worth up to $44.6 billion over six years, about 58.9 trillion won, but it can be canceled if the facility is not operational. It shows that in AI infrastructure a "contract" is not an "asset". The pressure does not stay with one company. Blackstone and Coty's non-participation in the Lambda investment and the withdrawal of Australia's Permos IPO followed, and Bloomberg Intelligence cut its forecast for 2030 neocloud capex from $1.27 trillion to $754.8 billion, a roughly 40% downward revision. When the news broke, the Nasdaq fell 3% and Nvidia's share price fell in the 5 percent range.

Put the two articles side by side and the conclusion is one sentence. Ownership on the side that "buys" chips is being tightened, and ownership on the side that "builds" data centers stands on a lease that can be canceled at any time. It is a phase in which AI infrastructure investment, once thought indispensable, is being re-evaluated as over-investment relative to demand.

## Underneath the debt are water and power

The reason the ownership issue does not stop at chips and buildings is that success or failure of the investment is decided further down. The "Science Alive 2026" report by Dong-A Science shows this bluntly. AI data centers are water guzzlers. A single 1GW-class AI data center takes in about 4 trillion won in cost and power equivalent to two large power plants or seven to eight SMRs. Power per rack has also exploded from the conventional 5 to 15kW to over 50 to 200kW in the latest GPU clusters. 99% of the input power turns into heat, so air cooling is no longer enough and liquid and immersion cooling are mandatory, and cooling efficiency decides the fate of the data center. A single text query uses 0.26mL of water, and a long query reaches 500mL, a bottle of drinking water. An evaporative cooling data center consumes water at the level of a city of 200,000 to 300,000 people per day.

Even site selection for major domestic projects already follows this logic. The GS AI data center to be built in the Bukpyeong Industrial Complex in Donghae, Gangwon, is 2.4GW in total, with up to 120 trillion won of investment planned by 2029. In the background of Donghae being chosen, the abundant power base and the possibility of seawater cooling themselves determined the site. More dangerous is the gap in the system. Domestic experts pointed out that existing water resource policy is designed around the "average" and does not fit AI data centers that shut down if the water supply is cut for even one minute. Day-level water management, diversification of water sources such as sewage reuse and seawater desalination, and closed-loop circulation need to be designed in advance. Power, water, and cooling are no longer the background; they are the variables that divide the ground on which infrastructure stands. The more ownership is conditional, the clearer this fact becomes.

## So what should a company own?

There are three implications for companies.

First, the "state of the art" is no longer "yours if you buy it". When approval, end user disclosure, and on-site inspection attach to the chip, the acquisition cost and lead time of cutting-edge GPUs inevitably grow. Korea is already in a phase where more than half of its exports depend on semiconductors. November semiconductor exports were $62.98 billion, about 83.27 trillion won, up 264.9% year over year and 51.8% of total exports, according to the Global Economic. If the US Congress is pushing to fold three bills, the AI Overwatch Act, the Chip Security Act, and the MATCH Act, into the FY2027 National Defense Authorization Act, with the exception clause for Samsung and SK's China plants the crux, then the more a company depends on overseas regions, the more it must reflect chip access risk directly in its execution plans. Of course, there are assets that gain value within this structure. While China's HBM is stuck at pilot production of the fourth generation, Samsung and SK Hynix are moving to the sixth generation. If Zhongxin Guozhi's production capacity shortfall continues until the end of 2028, that period is time that underpins the pricing power of the Korean memory industry.

Second, "single dependency" is not a performance issue but a financial risk. As Nscale proved, a GPU contract counterparty can stop construction, and the contract itself can be canceled. That is why a multi-vendor strategy, which checks the supplier's financial health and contract cancellation risk in advance and pairs data sovereignty with closed-network and on-premises options, has become essential. In the same context, there are views that finance, public, and defense AI projects, which presuppose their own execution environment inside a closed network, are relatively less affected by this supply restructuring. The policy direction is the same. The government plans to invest a total of 120 billion won next year in cultivating security-specialized AI. Four companies in defense, aerospace, and AI have started developing "Defense Sovereign AI", built on domestic infrastructure and data to block the leakage of military secrets, with the concept of making the control software that judges battlefield situations and assigns tasks an independent physical AI model. It is a morning when the closed network is moving from "alternative" to "main axis".

Third, not every task needs the cutting-edge model. According to Money Today, Nota applied quantization and non-uniform expert pruning to SK Telecom's in-house model A.X K2, shrinking its MoE expert modules by 15% and 20% respectively. In a test processing 64 Korean and English document summaries in parallel on four Nvidia B200 GPUs, time to first response dropped 17.2%, output tokens per second on the same resource basis rose 6.1%, and response quality was maintained at the existing level. The downsized model has been released on Hugging Face and is planned to be used for the operational efficiency of the government's "AI for All" project. The Korea Economic Daily also points out that US frontier AI is starting to lead not just in performance but in price. GPT-6.2 Sol is evaluated at $1.01 per task, cheaper than the leading Chinese models. It means the cost structure of the model layer is decoupling from the hardware layer. The more the economics of domestic models improve, the less reason there is to run everything on the overseas state of the art. An agent is a structure that chains multiple inferences in a single task. The per-token price becomes a direct variable of the automation budget. Model selection per task is no longer fine-grained optimization; it is a structural strategy that changes cost and supply risk at the same time.

```mermaid
flowchart TB
    D["Execution layer<br/>policies, autonomy, audit logs<br/>the only layer a company fully owns"]
    C["Chip<br/>Nvidia retains ownership<br/>on-site inspection, end-user disclosure"]
    B["Data center<br/>built on cancellable debt<br/>Nscale halts construction"]
    A["Water, power, cooling<br/>about 4 trillion won and two large power plants per 1GW<br/>decides success or failure at the bottom"]
    D --> C --> B --> A
```

*Figure. The layers of ownership. From the bottom up: water, power, cooling; the data center; the chip; and the execution layer. The further down, the more everything is rented, conditional, and re-evaluated. The only layer a company can fully own is the top one, which sets the rules of execution.*

## Ownership in an age when you cannot own

Tie this morning's three ownership stories into one line. The seller of the chips has taken ownership back, the owner of the data center has built on cancellable debt, and underneath it, water and power have drawn the limit of the investment. In an age where everything below is rented, conditioned, and re-evaluated, what a company can fully have is the layer just above it, the one that decides "how the agent executes, at what level of autonomy, under what policy" and leaves an audit record. This layer is not a model, not a chip, not a building. It is where the agent's intent meets the boundary of permission, where execution is left as a record.

That is why the value of the execution layer is growing now. The reason ThakiCloud's Agent-Native Cloud Paxis is officially out is here. It treats Skills, Tools, Policies, and Audit Logs as first-class resources, governs autonomy from L0 to L3 with policy gates, and executes in isolated sandboxes. CostRouter selects a model per task, removing the need for every agent task to run on the most expensive chip, and with ai-platform, a sovereign on-premises Kubernetes environment, you can take the execution base itself into your own hands. On a day when conditional chip supply is the news, the audit log is not a regulation; it is that interface.

The chips are no longer yours. The data centers may not be the builder's either. What is yours is only the rules of movement. In an era of rented infrastructure, the rules themselves are the wall.

## References

This article is based on the following news reports.

- E-Daily, ["We regret that they were smuggled out"... Nvidia holds 'ownership' to stop chip smuggling](https://www.edaily.co.kr/News/Read?newsId=01249686645677536&mediaCodeNo=257)
- Global Economic, [Korean semiconductor exports surpass 83 trillion won... US export controls and the HBM gap in the middle of the AI chip boom](https://www.g-enews.com/view.php?ud=202612110711357950fbbec65dfb_1)
- Money Today, [UK neocloud Nscale, hamstrung by a funding crunch... US data center construction halted](https://www.mt.co.kr/world/2026/12/10/2026121009541814339)
- Dong-A Science, [[Science Alive 2026] "AI data centers are 'water guzzlers'... the infrastructure technology gap"](https://www.dongascience.com/news/view/81359)
- Money Today, [Nota makes SKT's in-house AI model lighter... cuts time to first response by 17.2%](https://www.mt.co.kr/future/2026/12/10/2026121010182276596)
- Korea Economic Daily, [Is the cheap Chinese AI counterattack over... US AI starts to lead in price as well as performance](https://www.hankyung.com/article/202612113141i)
- Seoul Economic Daily, [Government to invest 120 billion won next year in cultivating security-specialized AI](https://www.sedaily.com/article/20125388?ref=naver)
- Seoul Economic TV, [Four companies in defense, aerospace, and AI join hands... developing land, sea, and air 'Defense Sovereign AI'](https://www.sentv.co.kr/article/view/sentv202612100147)
