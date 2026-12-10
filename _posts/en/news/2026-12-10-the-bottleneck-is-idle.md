---
title: "The AI bottleneck is idle capacity. Half of GPUs are asleep."
excerpt: "On December 9, an infrastructure company's event screen showed a public GPU utilization rate of 51.8%. The bottleneck does not disappear; it moves. The next stop is managing agent execution."
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/the-bottleneck-is-idle/"
seo_title: "The AI bottleneck is idle capacity, half of GPUs are asleep | ThakiCloud"
seo_description: "From chips to power, cooling, and memory. The AI infrastructure bottleneck keeps moving. Once the sleeping GPUs wake up, what runs on top of them, and where does the next bottleneck land?"
date: 2026-12-10
last_modified_at: 2026-12-10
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
audiobook: "https://drive.google.com/file/d/1mayPk8D44RC1Fk4ZOGccr9QY9cGc-f-U/view"
audiobook_label: "▶ Listen: 5-minute briefing"
audiobook_note: "NotebookLM audio overview (AI-generated)"
---

On December 9, a number appeared on the screen at an infrastructure company's event. Public GPU utilization: 51.8%. South Korea is a country where the government and the private sector are pushing to secure 260,000 GPUs. And yet more than half of the GPUs deployed for public use are, in effect, "asleep." The figure was presented by Acryl, a maker of GPU operating software, at its own event. The reason the company gave was surprisingly simple. "What stops a GPU is not the chip. It is network failure and the storage bottleneck."

![GPU racks, half awake and half asleep](/assets/images/the-bottleneck-is-idle-hero.webp)
*A visual metaphor for the article's key idea. One set of racks glows awake; the set across from it sits asleep in the dark. The chips are already secured, but what is idle, not what is running, is the bottleneck.*

## The bottleneck does not disappear; money follows

Let's trace where the money has been flowing. Not long ago, the entire procurement conversation was "can we buy GPUs." This year it changed, because the bottleneck moved toward power and cooling. On December 9, Samsung Electronics acquired Modex Solutions, a US data center cooling and HVAC company, for about $14.5 billion, or roughly 19 trillion won. It is the largest M&A in Samsung's history, bigger than the Harman acquisition, and it drew attention both inside and outside the group. Modex is a North American company with more than 110 years in thermal management and 29 production and service sites across 10 countries. Its customer base is global hyperscalers such as Amazon, Google, and Microsoft. The AI data center cooling market is projected to grow to about 78 trillion won by 2030.

This is not one company's story. Earlier in September, the Samsung Group invested $1 billion, about 1.3152 trillion won, in Helix, a US AI infrastructure company. The structure bundles Samsung SDI's energy storage, Samsung Electro-Mechanics' electronic components, Samsung C&T's construction, and Samsung SDS's data center build and operation into a single package. The "AI total infrastructure" configuration that sells semiconductors, power, cooling, and construction as a bundle has entered its final stage.

The conversation stacked another layer on top. On the same day, Broadcom reported its largest results ever. Fourth-quarter AI semiconductor revenue was $22.3 billion, up 245% year over year. 63% of total revenue came from AI semiconductors, and the next-quarter outlook is $26 billion. The driver is the custom AI chips that hyperscalers design themselves, that is, ASICs. Samsung Electronics and Broadcom are also advancing collaboration on HBM, 2-nanometer-class foundry, and advanced packaging on a scale of over $200 billion by 2030. The point to note here is that the bottleneck of competition is moving from "chip performance" to "HBM supply and foundry capacity." A forecast put out the same day has HBM demand for custom AI chips growing to 35 times that of 2024 by 2028.

Domestically, the government is accelerating the 14 trillion won AI data center build in Dangjin and Ulsan. It involves 7 trillion won in support each for the Dangjin Seokmun and Ulsan Mipo national industrial complexes. It was included in the five items totaling 16.4 trillion won in support disclosed at the Emergency Economic Ministers' Meeting on December 9. The biggest obstacle was not the land but the permitting process. For Dangjin, the key is the change of industry type for data center occupancy and raising the floor area ratio, currently 250%. For Ulsan, the power system impact assessment, which usually takes about six months, will be greatly shortened through prior coordination. Because SK Gas's LNG cogeneration plant is right next door, the power supply conditions were already in place, and what remained was the review schedule.

The bottleneck has not disappeared anywhere. It only moves. "Where you cannot buy" and "where you cannot run" are separate problems. And every time the bottleneck moved, the money piled up where it stopped.

```mermaid
flowchart TB
    A["Chip procurement<br/>can we buy it?"] --> B["Power and cooling<br/>can the grid cope?"]
    B --> C["Storage and network<br/>can we run it?<br/>51.8% utilization"]
    C --> D["Managing execution<br/>who, under what policy,<br/>at what cost, approved by whom?"]
```

*Figure. The migration path of the AI infrastructure bottleneck. Four stages: from chip procurement to power and cooling, to storage and network, and on to the next stop, managing execution. The bottleneck does not disappear; it only moves, and the money piles up where it stops.*

<!-- nlm-visual -->
![Key-concept summary infographic 1](/assets/images/posts/news/the-bottleneck-is-idle/en/nlm-infographic-1.webp)
*Infographic generated by NotebookLM from the sources.*

## Why the chip is sleeping

The 51.8% figure is exactly the latter problem. It means the GPUs were bought but they do not run. Acryl's diagnosis is that the cause is not the chip but the equipment that connects the chips, that is, the network and storage. The CTO directly pointed out that the network layer still depends on foreign hardware and software. So Acryl announced its storage operating software, STORAGEBASE, for the first time. It is built on the high-performance parallel file system Lustre, and it lets operators run Lustre, which previously had to be built hands-on by specialized staff, from a single web screen. The company said it will offer it as an integrated solution called "ACRYL AIDC," bundled with its existing GPU operating software GPUBASE. The company projects that operating software can lift utilization to over 90%. Since its first commercial supply of 1.1 billion won in July, GPUBASE has grown to a cumulative 5.5 billion won, and the market the company is aiming at is 550 trillion won in size.

Competitors are moving in the same direction. At a seminar on the 9th, ESNET Group previewed a full-stack AI business for 2027. The core is "how much it runs," going beyond capital investment. Having booked cumulative AI project orders of 160 billion won through the third quarter this year and a track record of building and optimizing 300 GPUs from multiple manufacturers, ESNET declared market entry with an "AI pod dedicated to enterprise inference" that combines RunAI, Splunk, and its internal solutions. A concrete example came with it. One insurance company's collateral validity review, which seven people had taken two weeks on, was cut to a single day, and automated review accuracy is 97%. It also put forward the frame that "AI-ready data is knowledge assetization," diagnosing that the real bottleneck of enterprise AI transformation is data quality and business knowledge.

Domestic cloud providers have moved past the race to secure capacity, from GPUaaS to gigawatt-scale AI data centers, and are entering the monetization stage. New entrants have also set a goal of securing 200,000 GPUs by 2030. The fight for position is in full swing.

When the unit of revenue becomes utilization, the AI infrastructure market splits into two stages. The "securing" stage and the "operating" stage. And the money is moving to the latter.

## The next bottleneck is already visible

GPUs waking up is not the end. What runs on the awakened GPUs, and who manages it, is the next question. At the same event, Megazone Cloud named next year the "first year" in which AI agents are deployed to the field in earnest. It also forecast that GPU workloads will shift from training to inference and agent operation. As workloads lean this way, the checkpoint and data transfer bottleneck becomes more pronounced. "What to run" becomes the question that surfaces before "how much more to buy." Unlike the training stage, agent workloads write and read checkpoints and intermediate results constantly, so the storage layer has no choice but to carry that load directly.

The shape of the models to be run is also changing. Upstage's Solar Mini 4.5 is a 34B-parameter MoE structure, but the part actually activated during inference is only 3B. It is a model designed to run on a single A100 GPU. On the global API platform OpenRouter, it crossed one trillion cumulative tokens processed within a week of release. Google went a step further. Minis is a task-specialized subagent that you set up in natural language without programming and call by email address. The concept is to deploy it in repetitive work such as onboarding procedures and sales reports. It supports multi-models including Anthropic Claude, and it has partner integrations built on more than 20 open standards.

The next question is who takes over that work. The outline of the answer shows in the diagnosis raised by Lee Seong-hoon, Vice President of Genesis Korea, at the "2027 Financial IT Innovation" conference on the 9th. If contact center AI maturity is broken into five stages from 0 to 5, most organizations sit at stages 1 and 2, that is, ARS and rule-based chatbots. Genesis, a global CX solutions company with about 8,000 customers worldwide, has made South Korea its strategic Asia-Pacific market and named finance, telecom, and retail its main target sectors. The contact center industry sees stages 4 and 5, that is, agentic AI, as the next battleground. The moment a consultation is handed to a person, the context breaks there. One of the Vice President's lines stood out: "Seamless context retention is the key." At the point where an agent completes an account change, a card reissue, or a credit limit increase without a consultant, the agent's value is redefined not by model performance but by "how well it takes over work without a break."

There is also the question of whether it can be managed. The signal came from the security market. Genians kept first place with a 49.6% share of the cumulative EDR public procurement market through the third quarter this year. It is a record that has continued for seven consecutive years since 2019. Domestic EDR customers spanning central government ministries, local governments, and financial institutions number 250, and it is expanding a subscription-based MDR service that combines AI threat analysis. The background is the spread of AI hacking. The entire attack process, from vulnerability scanning to automatic malware creation to targeted phishing, is being automated. This means the precondition for AI adoption is moving from "how good is the AI capability" to "how solid is the defensive posture." In public AI projects, security operations center integration, audit, and identity protection have already become selection criteria.

And there is the question of where to run it. Even Nvidia, the most profitable company in the AI industry, filed its quarterly report 10-Q late. It is the first delay in 20 years, since September 2006. It was a "material weakness" in the internal control of financial reporting, and behind it is a self-investigation over export control compliance. A case of roughly $2.5 billion in AI chips smuggled out, and US government sanctions on seven companies including Megaspeed, are the backdrop. The US Congress is also trying to put into the Defense Authorization Act an 18-month ban on Blackwell-class chip exports to China, a chip tracking obligation, and cloud "remote access" regulation for chips in overseas data centers. In this situation, "where to run it" becomes a compliance issue on the same footing as "how much to run."

Finally, how to watch it. Exem said at the Financial IT Innovation conference that monitoring targets are expanding to GPU utilization, model inference latency, token usage, and AI agent task success rate. Agents have now become "something to look after." Lay these questions out in order and you can see the shape of the next bottleneck the industry is preparing for. What runs, who takes over, whether it is managed, where it runs. And how to keep watch. The next bottleneck is not hardware. It is "managing execution."

## The next stop: managing execution

The moment work is delegated to an agent, the enterprise's questions have already changed. "Who, under what policy, with which model, at what cost, and who approved it." If you cannot answer these questions, utilization may rise but trust will not.

ThakiCloud's agent-native cloud Paxis is a formal product that has built these questions into the structure of the product itself. Skills, tools, policies, and audit logs are first-class resources, not add-on options. Each agent's execution happens in an isolated sandbox, and autonomy levels (L0~L3) and policy gates let the enterprise decide "how much it moves on its own." The same workflow runs whether on a public cloud or on sovereign on-premises K8s, and external systems connect through MCP connectors. Per-task model selection (CostRouter) hands work a small model can handle to a small model. The cost bottleneck has at last moved from the question of whether to buy chips to the question of choosing the right model for each task.

In an era where half the GPUs are asleep, enterprises will buy "operation," not chips. In an era where all the GPUs are awake, they will buy "trust that can be delegated." The bottleneck keeps moving. The question left is one: where the next stop is.

<!-- nlm-visual -->
![Key-concept summary infographic 2](/assets/images/posts/news/the-bottleneck-is-idle/en/nlm-infographic-2.webp)
*Infographic generated by NotebookLM from the sources.*

## References

This article was written by synthesizing the news below.

- Chosun Ilbo, [Broadcom Q4 earnings beat Wall Street expectations... AI semiconductor revenue up 245%](https://www.chosun.com/economy/int_economy/2026/12/10/TSGRZWRJARA7LGSR5QVODQZPRY/)
- IT Daily, [ESNET Group, having gathered data and infrastructure capabilities... full-scale AI business next year](https://www.itdaily.kr/news/articleView.html?idxno=243580)
- The Bell, [[The Bell] Acryl, from GPU to storage... strengthening AI data center operations](https://www.thebell.co.kr/free/content/ArticleView.asp?key=202612091134217680102511)
- AI Times, [[Dec 9] AI's new learning target is "AI" itself... reading and writing even the weights](https://www.aitimes.com/news/articleView.html?idxno=218243)
- Jemin Ilbo, [Google, Gemini Minis release... targeting the business automation market with AI virtual colleagues](https://www.jemin.com/news/articleView.html?idxno=851049)
- DDaily, [AI completes everything from consultation to card issuance... Genesis "seamless context retention is the key"](https://www.ddaily.co.kr/page/view/2026120917074441071)
- News1, [Nvidia late filing of quarterly report... "substantial fine if export control is violated" (summary)](https://www.news1.kr/world/usa-canada/6381871)
- Dong-A Ilbo, [Rubio "Transferring technology to a country trying to overtake the US goes against national interest"](https://www.donga.com/news/Inter/article/all/20261210/135173746/1)
- Munhwa Ilbo, [Hyundai Rotem teams up with NC AI, HD Hyundai Heavy Industries, and Korean Air for the country's largest land-sea-air defense sovereign AI](https://www.munhwa.com/article/11637537)
- The Bell, [[The Bell][Samsung's acquisition of Modex] From semiconductors to cooling equipment... AI infrastructure value chain](https://www.thebell.co.kr/free/content/ArticleView.asp?key=202612090830209440105070)
- Daily Security, [Genians, No. 1 in the EDR public procurement market amid the spread of AI hacking threats... 49.6% share](https://www.dailysecu.com/news/articleView.html?idxno=210125)
