---
title: "'In-House Build' in Finance Is Not a Place"
lang: en
excerpt: "In-house build accounts for 89.9% of the financial sector's AI budget, and interest in adopting agentic AI is 89.1%. In the same week that Google Cloud revenue grew 103%, Korea's largest buyer chose to build AI on its own. In-house build is not a retreat from the cloud. It is an event in which the unit of management moves to the agent."
seo_title: "Finance In-House Build at 89.9%: The Unit of Management Moves to the Agent"
seo_description: "The financial sector's AI in-house build share is 89.9%, and interest in agentic AI is 89.1%. With mandatory GPU location verification and a surging agent security market, today's news sorts out the four capabilities that in-house build actually buys."
date: 2026-12-01
last_modified_at: 2026-12-02
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - finance-ai
  - agent-governance
  - sovereign-ai
  - ai-security
  - inhouse-build
  - gpu-export-control
  - enterprise-cloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/finance-inhouse-build-not-a-place/"
audiobook: "https://drive.google.com/file/d/1Lft73jor8gSLil-aRHt1UZL5Y4LIrazC/view"
audiobook_label: "▶ Listen: 5-minute briefing"
audiobook_note: "NotebookLM audio overview (AI-generated)"
---

Imagine opening a bid document from a financial institution.

The first line of the functional specification does not ask "where to host the model." It asks "how far the agent may move on its own, which gates it must pass before acting, and where the trace of its actions is recorded." This is soon to stop being a scene of imagination.

According to a survey by Sekye Biz, the financial sector allocated 398 billion won to the cloud last year (up 15.1% year over year) and 145 billion won to AI. Yet the in-house build share of the AI budget is 89.9%. Nine out of ten will not be rented from the cloud or SaaS. Financial institutions will build them and run them themselves. The fact that the AI budget itself grew only 0.6% should be read together with this. Cloud budgets grew 15.1% while AI budgets stood still. It is a signal that the form of purchasing is changing.

In the same survey, the No. 1 critical issue in financial IT was "adopting financial services based on generative AI and agentic AI," with an interest level of 89.1%. The two numbers are close, but they point in different directions. 89.9% is a question of "who builds it," and 89.1% is a question of "what moves." The question this article takes up is the identity of "in-house build," which is changing its own meaning today, sitting in between.

![The unit of management, kept in-house](/assets/images/finance-inhouse-build-not-a-place-hero.webp)
*A visual metaphor for the article's key idea. Above the wide sea of rented cloud, the unit of management the financial sector keeps in its own hands.*

## Two Curves Drawn on the Same Stage

Looking at the other side of the same week makes the direction clearer. According to Pinpoint News, Alphabet's Q3 2026 revenue was $127.6 billion, up 25% year over year, of which Google Cloud revenue grew 103% to $30.7 billion. Class A shares closed at $295.16, up 7.35%. Gemini app users reached one billion. The world is accelerating in the direction of renting AI. The financial sector is going the exact opposite way. It has not stopped spending on the cloud. It has chosen not to rent the part where AI acts.

The same story unfolds on the supply side. According to Consumer News, Samsung SDS's cumulative revenue through Q3 was 10.8432 trillion won, and the share of transactions with affiliates came down to 78%, falling back into the 70s for the first time in 11 years since 2015. LG CNS's affiliate transaction share also dropped from the 60s to 51.8%. Cloud revenue is growing along with it. Samsung SDS's cloud revenue rose 13.7% to 2.2665 trillion won, and LG CNS's cloud and AI revenue reached 2.6329 trillion won.

That is to say, the axis of growth for domestic system integrators is shifting from group-company work to external AI and cloud. Samsung SDS has applied its agent platform "Fabrics" to the workflows of 220,000 people across 18 central government ministries, and LG CNS won the contract to host Naver Cloud in its Samsong data center.

Domestic platforms are putting their bodies toward monetization. According to the same Pinpoint News report, Naver is applying HyperCLOVA X to search and shopping ads, and Kakao is pushing to expand monetization through AI-agent-based ad placement and performance analysis services. If Google is lifting search traffic and enterprise cloud demand at the same time with its Gemini app, domestic platforms are each on the monetization trial stand in their own ad race. What deserves attention is that while the platforms are busy monetizing the agents they brought in themselves, the financial sector, their largest customer, is drawing the line for the agents that move internally on its own.

The stage is already set too. The average daily transaction value on internet trading is 76.1495 trillion won, up 27.2% year over year, and transaction count surged 53.1%. In a place where the volume of finance is this heavy, the value of agents handling that volume is self-evident. The demand side asks for in-house build, and the supply side puts in-house build capability on the display stand. It was a week in which the two curves moved in the same direction.

<!-- nlm-visual -->
![Key-concept summary infographic 1](/assets/images/posts/news/finance-inhouse-build-not-a-place/en/nlm-infographic-1.webp)
*Infographic generated by NotebookLM from the sources.*

## What the 89.9% Buys

The answer to "why in-house build" comes out when you look at what the No. 1 critical issue, that is "agentic AI," is. An agent is not a program you deploy and leave as is. It is on the moving side.

The numbers in the market are already reacting. According to a feature report by Seoul Economic TV, the global AI agent security market is projected to grow from $1.8 billion this year to $17.8 billion by 2033, an average annual growth rate of 38.9%. This is based on Grand View Research. SK Shielders is expanding its zero-trust methodology "SKZT" into the AI environment, and RaonSecure announced "OneAccess," an identity based on blockchain DID, and "OneShield" for threat blocking. Okta extended identity and access management to agents, and Palo Alto Networks formally launched its AI Gateway after acquiring Portkey. Security companies are moving in unison toward the agent side. That is a market position.

The domestic scene is more direct. Last February, Naver, Kakao, and Carrot banned the use of the open-source AI agent "OpenClaw" for security reasons. A "ban" is the strongest form of governance a company can use on an agent. You pull the ban because you cannot trust the execution environment. The security industry reached the same conclusion. The more work agents are introduced, the more "what permissions to give the agent and how to audit its activities" become the core variable in the adoption decision.

This is the real meaning of the 89.9%. It is the act of keeping the unit of management over agent behavior for yourself. In the same survey, the share of information security budgets expanded by 10.2%, and IAM, auditing, and data sovereignty were elevated to mandatory items in the AI adoption package. The moment the unit of management becomes a moving agent, "where to put it" is no longer a costly question.

## Even In-House, Not All of It Is Ours

Here, today's news pokes your back.

On the 30th of last month, Nvidia announced that it will expand its national security and export control compliance program. It is a measure to mandatorily apply "Fleet Intelligence," a GPU identification and location verification tool, to neoclouds outside the United States, and it currently covers more than 100,000 data center GPUs. The US Department of Commerce's Bureau of Industry Security (BIS) also issued a provisional final rule making remote access from D:5 countries such as China to data centers with a total processing performance (TPP) of 12 million or higher, roughly equivalent to 750 H100s or H200s, a licensing target. A 90-day transition measure applies to existing data centers.

Korea touches this measure immediately. As The Today organized, with the Gyeongju agreement (October 2025), 260,000 GPUs will be supplied to the government, Samsung Electronics, the SK Group, the Hyundai Motor Group, and Naver Cloud, and Korea's AI GPU scale will expand from 65,000 to over 300,000. The supply value is estimated at 10 to 14 trillion won. And there is one more practically important detail. The entities operating these GPUs are all companies outside the US. Conditions attach even on the way abroad. Domestic companies building data centers in the five countries of Malaysia, Indonesia, Singapore, Thailand, and Brazil must obtain direct BIS approval and cannot use the exemption provision for US companies. It is also a practical issue that the Nvidia announcement has no detailed criteria for distinguishing "neoclouds outside the US." How far it includes AI-specialized cloud lessors, domestic large cloud operators, and enterprises running their own AI infrastructure is the question left in the market.

What can gauge the weight of the announcement is the fact that CEO Jensen Huang held a closed-door meeting with three committees of the US House on December 1, eight days after returning from retirement. The chips are in Korea, and the location is reported to the US. In a world where the hardware layer has already become someone else's object of management, what the financial sector's in-house build really buys is the layer above the chips. Execution and governance where agents live and act. Amazon CTO Werner Vogels's direction overlaps here too. In Edaily, he stated that from 2027, AI agents will automate adversarial testing across the entire pre-release process, and that digital sovereignty is rising as a "non-functional requirement" alongside cost, performance, and security. Sovereignty has moved to a specification item: who can do what, and what trace it leaves.

## The In-House Build Specification

When you arrange this into a bid document, four lines come out.

First, the agent must be a first-class citizen. The skills, tools, policies, and audit logs the agent uses must exist as individually managed, auditable resources. They must not remain as code buried inside an application.

Second, the unit of autonomy is the task. In some positions the agent moves freely, and in other positions it moves only under human approval. That is why a flexible structure is needed that applies the strength of control differentially according to the regulatory level of each business.

Third, safe execution. Even a verified agent must work inside an isolated sandbox. What the OpenClaw ban showed is that the execution environment was insufficient.

Fourth, cost. According to Korea Wood, the K-AI Alliance of SK set AI usage cost reduction, that is token efficiency, as a core agenda for 2027. Yoo Young-sang, Chairman of the SK AI Committee, said that the AI flywheel is still staying only in the infrastructure, and that AI must become an essential service that customers are willing to pay for. Now that the model differs by task and GPUs are getting more expensive, "which model to use for which task" becomes a procurement item.

The alliance started with 7 companies in 2023 and has reached 54 member companies, and it aims for 100 companies and a corporate value of 100 trillion won in 2027. The meaning of the in-house build specification is right here. It is a list of capabilities that financial institutions can put in bid documents, manufacturers can apply to closed networks, and public institutions can bring into their own data centers. That is to say, it is an answer that does not depend on where it is.

```mermaid
flowchart TB
    Q["The buying question moves<br>from 'where is it' to 'what it does, who manages it'"]
    Q --> S["The four capabilities in-house build buys"]
    S --> C1["The agent as first-class citizen<br>skills, tools, policies, audit logs as separate resources"]
    S --> C2["Autonomy is measured per task<br>differential control by regulatory level"]
    S --> C3["Safe execution<br>inside an isolated sandbox even when verified"]
    S --> C4["Cost<br>per-task model choice, token efficiency"]
    C1 --> U["Capabilities that do not depend on place<br>bid documents, closed networks, own data centers"]
    C2 --> U
    C3 --> U
    C4 --> U
```

*Figure. The in-house build specification. As the buying question moves from 'where is it' to 'what it can do, what it has done, and who manages it,' the financial sector buys four capabilities.*

## The Lens of the Conclusion

Today's two numbers, 89.9 and 89.1, can be summarized in one line. The buyer's question has changed. "Where is it" has become the cheapest question, and "what it can do, what it has done, and who manages it" has become the question that sets the price. The financial sector's in-house build is the act of moving to a seat where agents are managed by one's own hand.

That seat already has a name in the market. ThakiCloud's Agent-Native Cloud Paxis is an agent-native cloud released as the official product v1.1. In Paxis, the skills, tools, policies, and audit logs the agent uses are managed as first-class resources, and the autonomy governance from L0 to L3 determines how far the agent can move. Every action passes through a policy gate and is left in the audit log, and execution happens inside an isolated sandbox. The connection to existing systems is handled by MCP connectors and the skill marketplace, and the in-house build inside the closed network that financial institutions demand comes in the form of sovereign, on-premises K8s (ai-platform). The cost question of "which model for which task" is answered by per-task model selection, CostRouter.

Of course, Paxis is only one answer sheet to this specification. Today's real news is the movement of the question. In the age of 300,000 GPUs where chips must report their location and agents are coming into the front line of finance, the value of in-house build has moved from place to unit. At the place where the unit has moved, the platform stands.

<!-- nlm-visual -->
![Key-concept summary infographic 2](/assets/images/posts/news/finance-inhouse-build-not-a-place/en/nlm-infographic-2.webp)
*Infographic generated by NotebookLM from the sources.*

## References

This article was written by synthesizing the news below.

- The Today, [[Hot Issue] Nvidia mandates GPU location verification for neoclouds outside the US... the boundary moves](https://www.the-today.com/news/articleView.html?idxno=94334)
- Pinpoint News, [Google Cloud revenue grows 103%... Naver and Kakao on the trial stand for AI monetization](https://www.pinpointnews.co.kr/news/articleView.html?idxno=509814)
- Edaily, [AI connects even the human brain... five future technologies drawn by Amazon's CTO](https://www.edaily.co.kr/News/Read?newsId=01735126645674256&mediaCodeNo=257)
- Consumer News, ["Reducing dependence on group work"... Samsung SDS and LG CNS with AI and cloud wings, preparing for a leap after 11 years](http://www.consumernews.co.kr/news/articleView.html?idxno=769281)
- Sekye Biz, [Financial sector's cloud and AI investment last year at 540 billion won... internet trading surges 27%](http://www.segyebiz.com/newsView/20261130518714?OutUrl=naver)
- Korea Wood, [SK sets a goal of 100 member companies and 100 trillion won in corporate value for the K-AI Alliance](https://www.woodkorea.co.kr/news/articleView.html?idxno=92925)
- Seoul Economic TV, [[Feature] As AI agents spread, security threats expand... a new market opens in the security industry](https://www.sentv.co.kr/article/view/sentv202611300178)
