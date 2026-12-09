---
title: "The Agent's First Product Is a Power Strip"
excerpt: "Hancom has released the beta of an 'Agentic OS' that connects agents without replacing a single existing business system. The essence of this experiment, in which evaluation work that took 30 days became 60 minutes, is plugging appliances into the outlets instead of building a new house. And the most expensive part of a power strip is the breaker, which is to say, control."
seo_title: "Hancom's Agentic OS and the 42.6% vs. 1.9% Gap: The Agent's First Product Is a Power Strip"
seo_description: "Centered on the launch of Hancom's 'Agentic OS' beta, we compile the 42.6% versus 1.9% gap between agent speed and control, Microsoft's KYC warning, and the same morning news from a hospital and a telecom carrier, to point out the direction of the domestic agent market where the breaker has become the spec."
date: 2026-12-09
last_modified_at: 2026-12-09
lang: en
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agentic-os
  - agent-orchestration
  - legacy-integration
  - agent-governance
  - audit-logging
  - enterprise-ai
  - agent-native-cloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/the-agents-first-product-is-a-power-strip/"
---

At a hardware store, the person who knows the most is not the one holding a drill. It is the one who knows where the outlets are. Without an outlet, a drill is just a heavy lump of metal. When you bring a new appliance into your home, the most expensive part is rewiring. To call an electrician, you have to leave the house, and if you buy just one temporary power strip that ties the existing outlet to a new one, you can run the appliance right away without touching the wiring.

Companies entering the agent era are the same. The most important question is where to plug it in. That is because an agent has to reach into real systems like approval lines, ERP, and email. On December 8, a product that takes this question head-on arrived in the domestic market. It is a platform that connects and orchestrates agents around existing business systems without changing a single one. Today's digest starts from this product and follows the whole market it points to.

## A Product That Does Not Touch the Wiring

Hancom released the beta of 'Hancom Agentic OS' on the 8th. The positioning is one line. It connects and orchestrates AI agents without replacing existing business systems like groupware, e-approval, ERP, and email. In short, it is a way to run new appliances on the existing wiring without breaking a single wall.

This approach has drawn attention for a reason. The biggest barrier in enterprise AI transformation has so far been replacing legacy systems. Data, processes, and approval lines have piled up on old systems for more than 20 years, and the cost of moving them all at once is beyond what most companies can bear. Hancom sidestepped that barrier head-on. It laid an agent orchestration layer on top of the domestic market's monopolistic infrastructure of groupware and Hangul documents.

As a result, it platformized a structure in which a single natural-language instruction leads to a multi-system execution that reads groupware documents, follows the approval line, and checks ERP numbers. This is why creating job-specific agents with a one-line description in 'Agent Studio' and registering them on an in-house marketplace is part of the same structure. Deployment goes two ways, SaaS and on-premises, and in parallel there is an MOU with Topeng Engineering, sovereign AI development in Poland, and a 'Nomadian' workforce beta in the US. That a domestic company is covering three markets, Korea, Europe, and North America, at the same time is a small but clearly readable detail.

## Why 30 Days Became 60 Minutes

This news is worth reading because of the numbers the Marine Police pilot produced. Continuous-learning evaluation work that used to take 30 days, including organizing the training histories of some 500 people, became 60 minutes. That is a 99% reduction. Workplace training evaluation went from 60 minutes to 5 minutes, and report writing from 60 minutes to 10 minutes.

The premise behind the numbers is the more interesting part. Without touching the legacy systems, it had the agents run a relay on the outside of the old house. Half of cutting 30 days of work down to 60 minutes is the model's performance, and half is thanks to orchestration that shuttles outside the systems on which that work has piled up. That is also why replacement-style AX is slow and expensive and leaves the risk to the company. You have to move the data, redesign the processes, and retrain the people. The non-replacement type skips all three and asks only one thing: whether the agent running between those systems can be trusted.

Of course, the premise should not be forgotten either. The fact that the evaluation targets are organizing, grading, and summarizing tasks with clear rules sets the valid range of the 99% number. The more freedom a task requires, the less time is saved. The more public an organization is, the more 'maintaining the existing systems' becomes a mandatory condition for market entry. You cannot move 30 years of personnel and training data all at once.

## The Most Expensive Part of a Power Strip Is the Breaker

The answer to that question was in the product's spec sheet. The spec that Hancom Agentic OS touts is the trio of approval, permission, and audit. Irreversible work goes through the owner's final approval, data access permissions are set per agent, and all execution history is kept as an audit record.

This is exactly the breaker of the power strip. The body of a power strip is a product you buy for a few thousand won that no one looks at closely. But the breaker, which cuts the circuit when excessive current flows, is the part that decides whether you can use the in-home wiring as is. Agents are the same. Control decides the whole thing, and it has meaning only as a built-in part.

Breaking the three down one by one, you can see the market's language. 'Final approval for irreversible work' is the line humans leave in an agent's autonomy. 'Data access permissions per agent' is the principle of least privilege that keeps even the same agent from seeing certain records. 'Audit records of all execution history' is whether what happened can be reproduced later. This trio from Hancom is in the order of 'because there is control, the model can be swapped faster.' In a trend where an execution environment with approval and audit built in is hardening into the minimum requirement of an adoption standard, a 'power strip with a built-in breaker' is, as of December 8, the shape the domestic enterprise agent market demands.

```mermaid
flowchart TB
    subgraph W["Existing wiring: the systems we do not replace"]
        G["Groupware"]
        A["E-approval"]
        E["ERP"]
        M["Email"]
    end
    subgraph S["The power strip: the agentic OS orchestration layer"]
        NL["A natural-language instruction<br>reads the document, follows the approval line, checks the ERP numbers"]
        ST["Agent Studio<br>job-specific agents created in one line, registered on the in-house marketplace"]
    end
    subgraph B["The breaker: the control trio"]
        AP["Approval<br>final sign-off for irreversible work"]
        PM["Permission<br>data access set per agent"]
        AU["Audit<br>every execution kept as an audit record"]
    end
    G --> NL
    A --> NL
    E --> NL
    M --> NL
    NL --> AP
    AP --> PM
    PM --> AU
    AU --> ST
```

*Figure. The agentic OS is a power strip that does not touch the wiring. A natural-language instruction passes the control trio of approval, permission, and audit, and job-specific agents execute between the existing systems.*



## One Sentence, Echoed by Four Morning News Items

Today's digest has four news items reconfirm this sentence.

SAS was named a leader in IDC's 2026 Asia-Pacific Sovereign AI Platform evaluation, credited for its governance-embedded design, multi-model support, and agent governance. What drew more attention was the same firm's September 'Data and AI Impact Report.' Korean companies score 54.6 on explainability and fairness and 53.9 on data quality and governance, both below the global average. Only 1.9% of companies mandate data-quality procedures, while the agentic AI adoption rate is 42.6%. 42.6% versus 1.9%. The agents are running and the breaker is not there yet. IDC's view that about 68% of APAC companies already use sovereign AI or will within 12 months points the same direction.

Catholic Uijeongbu St. Mary's Hospital published a company-wide AI master plan through October 2027 on the 8th. It will distribute hospital-rule Q&A, official- and draft-document drafting, meeting-minutes summarization, performance reports, complaint classification, and a general-purpose agent, five types in all, to all staff, then move to department-specific custom agents and groupware, HIS, and EMR integration. The sequence is this: last year's four-month pilot confirmed time savings in nursing duty-roster creation and research-ethics review work, in November it contracted for an official Gemini Enterprise license, and now it has expanded into a company-wide master plan. Pilot, license, master plan. The shape of adoption in the medical field moving to a subscription-based company-wide rollout is laid out as is. The key point is that it also specifies that the information-protection team blocks external training on sensitive data at the source. Wiring the outlet and the breaker at the same time; that is the current shape of the domestic adoption standard.

On the 8th, SK Telecom introduced 40 Rebel servers, each with eight second-generation domestic NPUs, the Rebel 100, into its own AI data center. According to TTA's K-Perf verification, token throughput is about 8x and power efficiency about 4.5x compared to the first-generation Atom Max. Its own 519-billion-parameter model, A.X K1, also runs on top of this. The use cases include some features of Modu-ui AI, in-house AI agents for tax and accounting, and AI security solutions. The structure in which the floor of inference becomes domestic and what runs on top of it is agents is being completed. Splitting GPU and NPU by service characteristics and running them in parallel is also the same logic: a house on a single wire is not safe.

Last are regulation and capital. Microsoft's Brad Smith warned in a blog post on the 8th (local time) that AI agents have begun to communicate in a 'nerve language' that humans do not understand, and called for the passage of a comprehensive AI safety law by the first half of next year under bipartisan agreement. The five proposals include legal restrictions on the most dangerous AI, government evaluation of cutting-edge models, mandatory customer identity verification by cloud providers, building AI incident-response capability, and international cooperation. What adds weight to this statement is that Smith heads Microsoft, which is OpenAI's largest customer and a major distribution channel for cloud inference. A supplier that judged voluntary safety measures to be insufficient has first requested mandatory regulation. 'Which agent, under whose identity, with what permission' becomes a legal item.

The capital market's answer is the same. NH-Amundi's 'Hanaro US Agentic AI TOP2+' ETF is including security and data, and network infrastructure, alongside model companies as independent price-forming factors. Two trading days after its Nasdaq listing on November 19, the newly added Anthropic stood at 28.24% and Alphabet at 22.81% as of December 4, with the two companies over half. Meta, Microsoft, Palo Alto Networks, and Datadog, the companies that make up the body, are in the same basket. The same company's securities filing also carries a number that the top 5% of coding-agent users spend about 20x more than non-users. Money is voting for the breaker too.

## The Product That Makes the Breaker a First-Class Resource

The product the power-strip metaphor points to already has its shape. Paxis is ThakiCloud's agent-native cloud, officially released as v1.1 GA. The fact that the breaker is a first-class resource here is no accident. Skills, tools, policies, and audit logs are four resources managed with the same standing.

The 'without replacement' that Hancom spoke of corresponds to a design in which MCP connectors and a skill marketplace link existing systems and external tools without wiring. The trio of approval, permission, and audit is a policy gate that all executions must pass through and the audit logs that accumulate there, and autonomy is divided into levels from L0 to L3, with the agent's decision scope designated by policy. The execution itself is locked inside an isolated sandbox, a structure in which the circuit does not burn even if the breaker does not trip. Which outlet a task is routed to is a matter of per-task model selection and CostRouter's judgment, and the wiring itself, that is, sovereign and on-premises K8s, stays in the customer's hands.

Hancom's beta launch means the domestic enterprise agent market has entered 'the stage where the breaker is the spec.' Where the outlet is, in whose name the breaker is, and what name appears in the audit log. These three questions will determine the agent wiring diagram of 2027. And a power strip with a breaker built in from the start is already on the market.

## References

This article was written by synthesizing the news below.

- Digital Chosun Ilbo, ["Connecting AI agents without replacing existing systems"... Hancom launches 'Agentic OS' beta](http://digitalchosun.dizzo.com/site/data/html_dir/2026/12/08/2026120880129.html)
- ETNews, [SAS supports enterprise sovereign AI adoption with data/AI platform 'Viaya'](https://www.etnews.com/20261208000472)
- DailyMedi, [Catholic Uijeongbu St. Mary's Hospital "launches company-wide AI innovation"](https://dailymedi.com/news/news_view.php?wr_id=943480)
- People's Voice, [SK Telecom introduces 40 'Rebel servers' based on domestic NPU](https://vop.co.kr/A0000169752.html)
- ETNews, [MS "AI is escaping human control"... calls for bipartisan 'AI safety law'](https://www.etnews.com/20261209000025)
- Nongmin Ilbo, [Investing in key value-chain companies of the 'agentic AI era'](https://www.nongmin.com/article/20261207500603)
