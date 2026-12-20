---
title: "The GPU Arrives in 14 Days, but the Permission Has Not Arrived Yet"
lang: en
excerpt: "Nvidia's 12-meter container cut equipment installation from six months to 14 days. That same morning, the US Senate passed three semiconductor bills by unanimous consent after an overnight session, but whether domestic production facilities get an exception is still undecided. Capital has already been converted into concrete. This post looks at why the remaining bottleneck has moved to permission and records."
seo_title: "The GPU Arrives in 14 Days, but the Permission Has Not Arrived Yet | ThakiCloud Tech Blog"
seo_description: "Nvidia's DSX pod installs in 14 days, LG CNS's AI Box in six months, and Hyundai Motor Group is putting 10 trillion won into Saemangeum while the semiconductor sector puts in 120 trillion. Meanwhile the three US semiconductor bills, the launch of WAICO, and the budget structure behind Korea's free national AI service all slow the pace of approval. A look at how the infrastructure bottleneck moves from capital to governance."
date: 2026-12-21
last_modified_at: 2026-12-21
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-infrastructure
  - export-controls
  - sovereign-ai
  - agent-governance
  - audit-logs
  - model-routing
  - thakicloud-paxis
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/gpu-arrives-in-14-days-permission-still-pending/"
---

Twelve meters, 504 GPUs. That is the most concrete number of the morning. The DSX pod that Nvidia unveiled packs 504 GPUs into a 12-meter container, is built at a Foxconn plant in Texas, shipped, and then installed on site. Equipment installation, which used to take six months, now takes 14 days. That is the Chosun Ilbo's report. Other stories the same morning described the opposite speed. The money had already been released, but there was still no answer on whether it could be spent. The real meaning of today's news sits in the gap between those two speeds.

## Six Months Became 14 Days

The data center industry has long been an industry of delays. According to a JLL survey, 57% of data center projects worldwide last year ran more than three months behind schedule, and lead times for major equipment are 50% longer than before 2020. Construction bottlenecks such as power supply, procurement of switchgear and cooling equipment, and a shortage of site labor could not keep up with AI demand. Expensive GPUs were secured and then sat idle because there was nowhere to plug them in, and that happened worldwide.

The answer came from factories rather than from the field. Nvidia published a standard modular design called the DSX pod, Crusoe moved to build a production plant dedicated to modular data centers, and Schneider Electric put forward a standard design that cuts on-site installation time by 80%. In Korea, LG CNS released the AI Box, a container-type data center rated at 1.2MW that holds up to 576 GPUs, and cut build time from two years to six months. The plan to build a campus in Busan that gathers around 50 AI Boxes is part of the same trend. SemiAnalysis expects integrated modular units to grow from 6% of new US data center capacity this year to 31% by 2030.

Modular is not a universal answer, though. Power, cooling, and operations staffing still have to be settled on site, and per-site power capacity and permitting decide whether a project succeeds. What a container cannot replace is land and electricity. That is also why, in Korea, the bottleneck is not buying GPUs first but securing the space and power to place them in first.

The point is that data centers are becoming manufactured parts with a fixed specification. Once building a site becomes assembling something in a factory, build time itself becomes the competitive metric. What changed is not the grammar of construction but the grammar of manufacturing.

## 10 Trillion Won and 120 Trillion Won

On the capital side, the morning could not have been better. On December 18, at the Government Sejong Complex, Hyundai Motor Group signed its first detailed investment agreements for the Saemangeum AI data center and its solar project. By Etoday's tally, the total investment has grown from 5.8 trillion won to about 10 trillion won. About 2.7 trillion won covers construction, about 2.2 trillion won covers the GPU buildout, and about 5 trillion won covers external colocation. The GPU buildout entity was approved for about 1.2 trillion won in support from the National Growth Fund, and it is targeting a groundbreaking in March 2027 and completion in 2029. A 200MW solar generation facility will also be built on 210 hectares of energy land for 344.2 billion won.

The semiconductor side looks similar. According to M-Economy News, Samsung Electronics' DS division will spend 76.8 trillion won on facilities this year and SK hynix in the high 40 trillion won range, for a combined total in the 120 trillion won range. Cumulative investment from Q1 through Q3 alone was 83.9669 trillion won, and SK hynix is up about 75% from a year earlier. HBM4 mass production has started, and the mass production schedule for Cheongju M15X has been moved up.

To sum it up: the bottleneck in AI infrastructure is no longer money. Capital was converted into concrete long ago.

## What Comes Out of the Meeting Room

Then a story from a meeting room cut straight across this trend. After an overnight session on the 20th, the US Senate passed the export control modernization bill by unanimous consent, meaning without objection. According to Financial News, it carries three provisions: an AI oversight act, a semiconductor security act, and the MATCH Act. They ban exports of the highest-performance AI chips to adversaries, make chip location verification mandatory, and put sales and maintenance of equipment in allied countries under control. The MATCH Act would bring advanced manufacturing equipment such as ASML's immersion deep ultraviolet lithography systems under regulation, covering both new sales and the maintenance of equipment already in the field.

The most worth reading part is in the exception clause. Whether Samsung Electronics and SK hynix get an exception recognized for their production facilities inside China is still unconfirmed. After Congress failed, for the first time in 65 years, to pass the annual National Defense Authorization Act, the bills were bundled into a separate package and rushed through just before the session ended. The House is expected to face a suspension-of-the-rules procedure on the 21st, so if the president signs, there is still a chance the package becomes law this year.

The regulatory hand does not stop at chip sales. The US Commerce Department put into effect on the 19th of last month a rule restricting remote access to advanced AI chips in overseas data centers, and existing providers have until February 17 next year to obtain a license. By Digital Today's tally, compute available to Chinese companies, counted in Nvidia H100 equivalents, is estimated to grow from 4.6 million units by the end of this year to 8.8 million by the end of next year, and 43% of that increase comes from remote use in overseas data centers. If controls tighten, both cloud operators and the memory industry have to revise their plans.

## Two Clocks, One Landscape

The same day confirmed that regulation is also moving up from individual chips to international organizations. According to Electronic Times, the World Artificial Intelligence Cooperation Organization (WAICO), whose founding agreement was signed by 29 countries including Russia, Belarus, Brazil, and Cuba, held its first full board meeting in Shanghai and opened for formal operations. China's Vice Foreign Minister Ma Zhaoshi is board chair and Chen Jie is the first secretary-general. Foreign Minister Wang Yi laid out six support measures for member countries, covering sovereign AI large-model building and training under each country's own control, high-quality training databases and an open source ecosystem, financial support, and workforce training. China characterized US-led control of advanced AI technology in exactly this way as a silicon curtain and wrote its opposition to that into the statement.

The United States, for its part, is expanding cooperation with allies including Korea, Japan, and Europe. Korea sits between the two blocks without being a member of that organization and without being a core partner of the US-led one either. So what options are left?

On that landscape, domestic policy also moved at its own pace. Three services, SKT's A.ll, KT's Eum Cube, and Kakao's TokTok Baksa, officially launched on December 15 as free AI for the whole country. According to Inthenews, next year's government budget is 250 billion won, and 170 billion won of that, or 68%, goes straight into infrastructure such as GPUs. That is roughly the scale of leasing about 2,000 Nvidia B200 units. Agents get 50 billion won and operations 30 billion won. The three companies' own assessment put performance at around 90% of overseas free AI services, which left a gap with the government's announcement, and coding and other technical areas were acknowledged as weaknesses.

The structure is one that puts money into infrastructure and leaves verification behind. Securing sovereignty and securing trust are not the same job. The place where money is spent and the place where trust is earned move separately.

## Where Speed Turns Into an Incident

Speed without permission. That is what the third story of the morning said. According to Tax and Finance Daily, ARTEX, an AI penetration testing tool that a researcher at the Chinese security firm ThreatBook published on GitHub in July, turned into an actual attack tool once it spread as open source. It was taken down in early October, but copies had already spread, so the takedown failed and the US Federal Bureau of Investigation issued a warning. AI-based cyber attacks that CrowdStrike responded to grew from 5 incidents in July to 457 in November, close to half of all intrusion response cases.

Domestic tallies point the same way. SK Shieldus's Top-CERT team analyzed the 190 major intrusion incidents disclosed between January 1 and December 9 this year. Setting aside the 75 still under investigation, the order is 39 incidents involving software supply chains and outsourced vendors, 36 exploiting web server vulnerabilities, and 16 cases of abnormal access to APIs and lookup functions. According to IT Chosun, TVING leaked about 39.54 million accounts after an operational access key stored in its development environment was taken out, and at the NHN Cloud Gwangju region a GPU driver vulnerability was exploited to compromise the virtualization management infrastructure, after which follow-on damage spread to customer companies.

Here is the counterargument. What if you used the same structure for defense? Removing the tool cannot stop copies that already exist. An agent team that automates everything from reconnaissance to intrusion becomes a weapon on the attack side. Narrow the range of calls it may make, attach human approval, and record every execution, and it flips into an asset that finds and fixes an organization's own vulnerabilities. Standing up defensive automation before offensive automation is the realistic answer.

The coldest part is the cost. In Theori's Korea experiment, attack code that eight months ago took 350 dollars and 25 hours and still failed now succeeds for 4.24 dollars in 13 minutes. The threshold has collapsed. That is also why the Newsclaim report that even shredded documents were reconstructed from photographs in 20 minutes is frightening. What disappeared was not erased so much as left in place, hidden.

## Records Become the Pass

The point where this morning's stories line up is exact. Hardware arrives from a factory in 14 days, capital is released at 10 trillion won and 120 trillion won, and regulation is decided after an overnight session in a meeting room. Those three clocks cannot run at the same speed, so the gap a company has to carry always piles up in the operations layer. That layer is what we call governance.

ThakiCloud Paxis is the Agent-Native Cloud placed where that gap is managed, and it is a v1.1 GA product. It treats Skills, Tools, Policies, and Audit Logs as first-class resources. Policies decide what an agent is allowed to do, a policy gate decides whether it is allowed at that moment, and Audit Logs keep the basis for that decision. Autonomy is divided into levels from L0 to L3, which sets the approval level. Execution happens inside an isolated sandbox, and connections to external systems are standardized through MCP connectors and a skill market. Running ai-platform on sovereign or on-prem Kubernetes to secure data sovereignty rests on the same structure.

Let's look at how this setup answers the three questions today's news raised. First, as regions multiply and accelerators spread across them, not being tied to a single vendor matters. Paxis has a CostRouter that picks a model per job, so each task is assigned the best-fit model, and when supply or regulation changes you swap the routing. Second, in a structure where 68% of the budget goes straight into infrastructure, the unit price of inference becomes the question of whether it is sustainable. The more fixed the budget, the more where the money goes has to be built into the system rather than written in a document. Third, when operational keys leak and shredded documents are reconstructed in 20 minutes, the answer is isolation of execution and records. Only when who accessed which information and when it was destroyed remains on record does automation become explainable.

To sum up, this morning's three clocks are saying this. Building the site has already been handed to the factory, and putting up the money is done. What is left is writing down who allowed what. The thicker that record, the further an agent gets to take the controls. The speed has already arrived. All that is left is to make the pass.

## References

This post was written by combining the following news reports.

- Etoday, [Hyundai Motor Group puts the Saemangeum investment into motion... AI data center expanded to a 10 trillion won scale](https://www.etoday.co.kr/news/view/2663158)
- Chosun Ilbo, [With construction delays piling up... AI data centers are now delivered as containers](https://www.chosun.com/economy/tech_it/2026/12/21/JA2H5OL7INDMRMM4HK72TVPZWE/?utm_source=naver&utm_medium=referral&utm_campaign=naver-news)
- M-Economy News, [Samsung Electronics and SK hynix to invest in the 120 trillion won range in semiconductor facilities this year... going all out for AI demand](https://www.m-economynews.com/news/article.html?no=74643)
- Digital Today, [US export controls to China delayed... impact on domestic memory demand and expansion?](https://www.digitaltoday.co.kr/news/articleView.html?idxno=723798)
- Financial News, [US Senate passes three semiconductor bills unanimously... Korean companies watching closely too](https://www.fnnews.com/news/202612210702301602)
- Electronic Times, [China builds an AI coalition with Russia and Brazil... the US cooperates with Korea and Japan](https://www.etnews.com/20261220000117)
- Inthenews, [[Weekly AI Note] The growing pains of 'AI for All' after its first step... could it become the first step toward securing AI sovereignty?](https://www.inthenews.co.kr/news/article.html?no=96119)
- Newsclaim, [AI that reconstructs even shredded documents: the destruction of information security...](https://www.newsclaim.co.kr/news/articleView.html?idxno=3087767)
- IT Chosun, [The hacking threshold AI has lowered... targeting supply chains, credentials, and APIs](https://it.chosun.com/news/articleView.html?idxno=3000000003723)
- Tax and Finance Daily, [ARTEX, an AI tool built for security checks, turns into a hacking weapon worldwide](https://www.tfmedia.co.kr/news/article.html?no=209903)