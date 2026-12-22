---
title: "From Selling Chips to Keeping Them"
lang: en
excerpt: "Nvidia chose rental over sale. It is a structure that keeps ownership and splits $5 and $3 per hour between the two sides. On the same morning at home, a contract came out offering to take on the period after completion and to sell construction and managed operations together. This post traces how utilization and records, not assets, become revenue."
seo_title: "Nvidia's Move to Rental Shifts It Into the AI Datacenter Operations Market | ThakiCloud Tech Blog"
seo_description: "Nvidia's Vera Rubin rental split of $5 and $3 per hour, LG CNS's 238.8 billion won build plus 182 billion won in managed operations at Samsoong, GS ITM taking on operations after completion, and Hana Bank's 30 minutes down to 10 seconds. Reading the move from assets to utilization and records through the Paxis lens."
date: 2026-12-23
last_modified_at: 2026-12-23
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - gpu-economics
  - ai-infrastructure
  - datacenter-operations
  - agent-native-cloud
  - audit-logs
  - sovereign-ai
  - thakicloud-paxis
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/selling-chips-to-keeping-chips/"
---

The unit for counting GPUs is quietly changing. It means leaning toward borrowing an hour instead of buying a card. On the 22nd (local time), Nvidia CEO Jensen Huang appeared on the 'No Prayers' podcast and, in his first interview since returning, paired an apology for a "grave personal mistake" with a plan to grow AI chip rental into what would be the largest recurring revenue stream in the world (Yonhap). That same morning in Korea, the judgment that returns on GPU investment are decided after completion was written at the front of a business plan (Digital Daily). The sellers, the lenders, and the operators pointed in the same direction on the same morning. This post ties those three lines together as a single invoice.

## Why They Chose to Keep Them Instead of Selling

Nvidia has sold chips all along. As concerns about diversion to China and compliance risk grew, it put forward a model that picks rental instead of sale in regions where rules appear to apply (Yonhap). The rental terms are not simple. Nvidia keeps ownership, inspects the equipment on a schedule, and verifies the identity and location of the chips. A company that sells hardware leaves management authority sitting next to its own product.

Is regulatory change behind this? The Export Control Modernization Act that the US Congress passed contained provisions for tracking the location of advanced chips and detecting smuggling out of country, and a companion measure to raise allied equipment export controls to the US level was handled alongside it (Electronic Times). In a phase where AI compute infrastructure itself becomes an object of security management, the manufacturer chose not to give up a right it can take back. A sale books revenue once. A rental splits revenue every year. Why does Nvidia keep insisting on the phrase "largest recurring revenue in the world"? For Korean finance and the public sector, the shape of the question changes too. Who owns the chips and who controls them rises to the first item in the adoption decision, ahead of which vendor's equipment you use (Yonhap).

## Five Dollars an Hour, and Then Three

The most concrete part is the allocation table. Nvidia proposed that when it supplies its next-generation chips, Vera Rubin, to cloud providers outside the US, it takes $5 per chip per hour of rental and the cloud provider takes the next $3. Anything above $8 the two sides split. The terms are not final yet (Yonhap).

Once this table is fixed, the lines under the cost table of Korean cloud providers change. That is why the industry says neocloud operators, whose model is to buy chips and widen the rental margin, could see their share shrink (Yonhap). At the same time the gap between the layers narrows. Jensen Huang forecast a flow where large companies such as Walmart, ExxonMobil, and Ford keep training open models to build AI of their own. The number of middlemen left between a hardware company and the firms that use it gets recalculated.

## The Side That Will Run It After Completion

The same shift showed up in Korea as a contract. GS ITM decided that after it completes a downtown Seoul data center in the first half of next year, it will take on monitoring and maintenance directly and provide colocation and server hosting services (Digital Daily). The design secures large power capacity in advance, doubles up power and cooling, and leaves space open ahead of time for conversion to liquid cooling.

The difficulty of building a new building in the capital region works the same way. Under the Distributed Energy Activation Special Act, a new power facility of 10MW or more has to pass a power grid impact assessment, so new construction downtown is not affordable in cost or in schedule (Digital Daily). GS ITM leads with roughly 1,300 client companies, more than 6,000 projects, and a track record of migrating and integrating data centers for GS Caltex, the LS Group, Cleanpia, and Tmap Mobility. In a market where expensive GPUs keep ending up at low utilization, the calculation has flipped. Utilization is what produces results.

## 238.8 Billion Won and 182 Billion Won

LG CNS finalized the Samsoong data center as a structure that sells building, operation, and space together. The Phase 2 construction contract is about 238.8 billion won and the work is scheduled to close in May 2027. The colocation contract with Naver Cloud runs through May 2035, and a separate managed operations contract is about 182 billion won. In April the company disclosed a colocation contract worth 603.4 billion won, which became known as the largest of its kind in Korea (Newsway).

The technology side points the same way. At the Samsoong Center, with a total received capacity of 80MW, the plan is to install liquid cooling infrastructure that cools the chips directly and finish construction and validation by next year. General air cooling tops out at 20 to 30kW per rack, while high-performance GPU server racks have climbed past 200kW (Newsway). Cooling and power stopped being a construction detail and became an entry barrier.

Memory moves on the same logic. SK hynix is preparing a validation facility provisionally named the "SK AI Testbed" in south San Jose, US. It occupies part of a building of about 3,100 pyeong of total floor area, bought in April this year for 49.5 million dollars, about 66 billion won. The company will build a 1MW to 5MW class environment in stages and actually run generative AI on customer chip platforms from Nvidia, AMD, and others (Herald Business). From HBM4E, customized products that design the bottom base die per customer go into full swing, and in the third quarter global HBM share by revenue was SK hynix 44%, Samsung Electronics 35%, and Micron 21% (Counterpoint Research). The winner is the one who validates the customer workload first, not the one who shows up with a spec sheet.

## The Map Power and Location Are Redrawing

With construction blocked in the US, investment pushed out along a detour. Meta broke ground in July on a 10 billion dollar data center campus in Alberta. MS is building a facility of about 27,000 square meters in Toronto. Anthropic came in with its first lease contract in Canada, in Nova Scotia (E-Daily). Canada currently has about 8GW under construction or on the plan, and more than 30GW is possible if power application projects also materialize, the report said. Mississauga banned new data center construction for a year in September, and the City of Toronto introduced a moratorium measure in December. Even inside the US, projects across 47 sites were delayed or withdrawn.

How the entry method changed is worth reading too. Anthropic chose a lease contract instead of buying land as its first foothold, which shows that a pay-for-what-you-use specification is becoming the default channel in the global market. As long as power, water, and permitting stay the bottleneck, this flow is likely to continue.

Pressure on sovereignty is growing as well. Readings come out that if data sovereignty momentum strengthens, the pace and cost of global clouds expanding regions in Korea will change, and domestic GPU demand and sovereignty requirements can come back together (E-Daily). Whose the asset is, and whether work runs on top of it, are two questions to ask separately.

The map is being redrawn at home too. On the 22nd, the government named semiconductors, physical AI, and AI data centers as the three growth engines in the "2027 Economic Policy Direction." The plan brings the SK Ulsan data center up for the first time at 40MW in December 2027, follows it with Samsung SDS's 60MW build in Gumi, then extends to the 1GW line in Honam and Dangjin and Naver's Sejong expansion. Behind it, two constraints cross: power supply and site acquisition. In March 2027 the AIDC Special Act takes effect, and subordinate legislation such as batched permitting and exemption criteria for power grid impact assessments will be prepared (Electronic Times). Assets are clearly increasing.

## Monitoring Became a Market of Its Own

Monitoring tools started to make a product market. TeamStone is expanding the supply of "OnTune V5" into manufacturing and finance. It applied the tool to monitor the production management system of an AI center at Manufacturer S across about 1,000 servers, and S Fire is monitoring about 2,000 servers along with GPU, Kubernetes, and cloud environments in one place. Internet-only bank K is watching GPU utilization per MIG instance in real time. Choose a vLLM-based service and it shows the connection chain all the way from pods and containers to MIG instances and physical GPUs (Digital Today). Support for the older version ends at the end of 2027, so replacement demand follows. Domestic competitors such as Huterlab also put GPU monitoring at the center of their pitch, so this area is already a competitive market (Digital Today).

Observation and alerting became basic requirements of adoption. Buildings multiply, chips multiply, and there is already a standard for putting a monitoring system in place. The question left over is how many pieces of work got finished on top of it.

## Counting Finished Work Instead of Assets

The unit of results gets set by the work side in the end. Hana Bank is deploying a generative AI-based corporate credit assessment system at all of its branches, drafting a review opinion that used to take more than 30 minutes in 10 seconds, and expects to save more than 27,000 hours a year. Shinhan Financial Group developed about 1,700 AI agents this year and plans to extend the "department head persona agent," which transplants the know-how of department heads, across the whole group. Woori Bank is investing about 88.4 billion won to build 175 agents, and NH Nonghyup Bank folded the AI specialist AgileSodA into a subsidiary (IT Chosun). With the AI Basic Act in force and financial regulator guidelines revised, controlling and auditing AI that now holds more authority became a separate investment area in the same breath. The number of tasks that finished safely became the unit of results.

## What Stays on the Rental Invoice Is the Record

You can tie this morning's three lines back together here. Nvidia said it will keep ownership and verify identity and location. GS ITM and LG CNS started selling what comes after completion. Hana Bank's 10 seconds shows that a completed task is what makes the result. The era of operating assets has opened.

ThakiCloud looks at this point head on. Paxis is ThakiCloud's Agent-Native Cloud and goes out as formal product v1.1 GA, treating Skills, Tools, Policies, and Audit Logs as first-class resources. In a market where rental becomes the standard, you can substitute those four and see why they are needed.

First, the billing unit. In an environment where time becomes money, cost has to be cut by work unit as well. That is why Paxis's CostRouter handles per-task model selection, and precisely for that reason the design of inference unit price becomes a condition for the business to survive.

Next, identity and location. The same requirement a manufacturer states, that it keeps inspection authority over its own chips, attaches to agents inside an organization. Paxis records who ran what through a policy gate and audit logs, opens autonomy in stages from L0 to L3, and keeps execution isolated inside a sandbox. The audit log is close to a receipt attached to a rental invoice.

Last, the movement of location. While power and permitting push investment away, work has to keep running, so workloads have to travel between several execution environments. Paxis's sovereign and on-prem Kubernetes-based ai-platform, MCP connectors, and skill market work in the direction of letting business knowledge move without being tied to one asset. The transplanting of department head know-how that Shinhan Financial described gets reproduced on the same structure.

Three items worth checking before adoption:

First, check whether ownership of the chips and servers, inspection authority, and the scope of data held are written as one sentence in the contract.

Second, settle in advance who reports utilization and usage after completion, and in what unit.

Third, settle together how many tasks the agent finished and in which measurement that record is kept.

Not how many GPUs you bought. What you finished is what makes the invoice.

## References

This post synthesizes the news items below.

- Yonhap, ["Jensen Huang Bows His Head... Plan to Grow AI Chip Rental Into the World's Largest Recurring Revenue"](https://www.yna.co.kr/view/AKR20261223019100009?input=1195m)
- Herald Business, [SK hynix Builds an 'AI Testbed' in Silicon Valley... Raising Customized HBM Competitiveness](https://biz.heraldcorp.com/article/10977855?ref=naver)
- Digital Daily, ["Returns on GPU Investment Are Decided After Completion"... GS ITM Targets the AI Datacenter 'Operations' Market](https://www.ddaily.co.kr/page/view/2026122210364242436)
- Newsway, [Build It, Operate It, and the Space Too... LG CNS's Data Center Revenue Formula](https://www.newsway.co.kr/news/view?ud=2026122215191217682)
- E-Daily, [Data Center Construction Blocked in the US... Investment Pours Into Canada](https://www.edaily.co.kr/News/Read?newsId=02617446645681472&mediaCodeNo=257)
- Digital Today, [TeamStone Expands 'OnTune V5' Supply in Manufacturing and Finance... Targeting AI and GPU Monitoring](https://www.digitaltoday.co.kr/news/articleView.html?idxno=724750)
- IT Chosun, [[Farewell 2026] Work That Took 30 Minutes, Now 10 Seconds... The AI Agents That Changed the Work Environment](https://it.chosun.com/news/articleView.html?idxno=3000000003079)
- Electronic Times, [US Chip Control Bill Passes, China Warns of Retaliation, Europe and Japan Push Back](https://www.etnews.com/20261223000017)
- Electronic Times, [["2027 Economic Policy Direction"] Growth Led by 'AI Infrastructure'... Race to Invest in Semiconductors, Physical AI, and Data Centers](https://www.etnews.com/20261222000266)