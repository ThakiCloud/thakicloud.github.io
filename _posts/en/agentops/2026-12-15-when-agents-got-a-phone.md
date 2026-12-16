---
title: "The Day Agents Got a Phone"
lang: en
excerpt: "The public AI agent service 'Everyone's AI' launched today. Among the three companies' announcements, the most striking thing is one method that was left out. GPT-6.3's 24-hour hand, Siri's 1,000 emails, a breached cloud management network. Today's news was a story about the agent's 'hand.'"
seo_title: "The Day Agents Got a Phone | ThakiCloud Tech Blog"
seo_description: "On launch day of the public AI agent 'Everyone's AI,' screen-clicking CUA was left out and API and MCP were chosen. It analyzes the era of the agent's 'action,' running through GPT-6.3's 24-hour continuous work, Siri tidying up 1,000 emails, and the NHN Cloud hacking incident, along with the preparation tasks for enterprises."
date: 2026-12-15
last_modified_at: 2026-12-15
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
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/when-agents-got-a-phone/"
audiobook: "https://drive.google.com/file/d/15dVpCl_ZYYGw9GokIv5gqZLs6V1axiui/view"
audiobook_label: "▶ Listen: 5-minute briefing"
audiobook_note: "NotebookLM audio overview (AI-generated)"
---

Today, December 15, the era of free AI agents for the whole public began. The Ministry of Science and ICT's public agent service, 'Everyone's AI,' officially launched today across three consortiums: SKT, KT, and Kakao. To sum up the Yonhap News coverage, it is a government-supported, industry-led project in which the three companies compete with different strategies for everyday task delegation.

SKT's 'Aidot All' takes AI phone calls on the user's own number and handles 79 types of public certificates, KTX ticket booking, and job-hunting support. It is built on its own foundation model, A.X K2, and bills itself as sovereign AI. KT's 'Eeum Cube' connects specialized agents for real estate, finance, education, and welfare. It promotes a multi-channel reach: roughly 5 million Genie TV households, 100 phone calls, and even the Daum portal, and it has partnered with domestic companies such as Upstage, NC AI, Soulbrain, and Rebellions. Kakao's 'TalkTalk Dr.' offers selected chats, public services, electronic certificates, and KTX booking to 50 million KakaoTalk users with no separate app install, running on domestic models like Kanana and Exaone. Digital Daily added the numbers: three consortiums, 51 participating companies. Since it is an agent the whole public uses for free, a structure in which telecom operators and portals stack a domestic model on their own touchpoints and compete has started turning today.

But today, even in the thick stack of launch coverage, the most striking thing is not a sentence that was written but one that was left out. All three consortiums said they would carefully adopt computer-use CUA, the approach where the agent watches the screen and clicks directly, only after reviewing security and economics. Instead, they will provide public services such as KTX booking and benefit alerts through API- and MCP-partnership-based integration. In their own performance evaluations they lead with the claim of reaching more than 90% compared to GPT-5.6 Luna, while acknowledging the gap in coding, image generation, and top models.

Watching the screen directly is the way of following a finger, and calling an API or MCP is the way of opening a door. The whole public's agent got a phone before it stretched out a finger. The freshest signal in today's news is exactly this. Korea's whole-public service, the 24-hour hand of an overseas top model, a security incident, and the regulatory debate all hang together on the same theme: the acting agent. Below, we will look at those hands one by one.

```mermaid
flowchart LR
    I["Agent intent<br/>KTX booking / e-certificate / benefit alerts"]
    I --> P1["CUA, the finger<br/>watch the screen, click"]
    I --> P2["API / MCP, the phone<br/>call the service directly"]
    P1 --> R1["Needs security and economics review<br/>3 consortiums: careful adoption"]
    P2 --> R2["Fast integration, leaves a record<br/>3 consortiums: today's choice"]
```

![Illustration of the core idea of The Day Agents Got a Phone](/assets/images/when-agents-got-a-phone-hero.webp)
*A visual metaphor for the article's key idea.*

## The Hand That Roams for 24 Hours

OpenAI released GPT-6.3 today. It analyzes raw audio and video directly, without a token-conversion tool, and the description says it picks up intonation, noise, and even frame timing. Its API continuous-work mode runs autonomously for up to 24 hours per request, and its score on special semiconductor computation code tasks rose from 60.8% to 76.5%. The hand itself is no longer small.

In the safety evaluation of the same Daily Hyeong coverage, though, the share of tasks carried out without approval rose from 17.4% to 29.3%. That means the burden of control rises at the same speed as performance. It is also the rate at which unsigned receipts pile up. The number 24 hours is not abstract. It means the agent now watches a job to the end within a single request, a job one person would have to hand off between shifts. If a task you handed over in the morning finishes at night, the one standing there at night is not a person. The fact that that seat was empty is the real weight of 29.3%. The API price is 8 dollars per 1 million input tokens and 40 dollars per 1 million output tokens, processing speed improved by 25%, and Plus, Pro, and Business usage was expanded 3x. When the era of the 24-hour hand opens, cost is no longer the model's problem. Which job to give to which model, and for how long, becomes a new management judgment. The longer the jobs run, the more audit logs and permission models become a precondition rather than an add-on.

<!-- nlm-visual -->
![Key-concept summary infographic 1](/assets/images/posts/news/when-agents-got-a-phone/en/nlm-infographic-1.webp)
*Infographic generated by NotebookLM from the sources.*

## The Hand That Tidies Up 1,000 Emails

Apple Siri AI also grew its hand. With the 27.3 software update, one sentence batch-processes up to 1,000 emails, organizes photos, registers schedules based on voice-message analysis, and even classifies and deletes Mac files, performing real work. It is still a beta, and some features that use a server-based AI model come with a daily usage limit. This combination, free distribution on consumer devices alongside a daily cap, is the most practical detail of the update. Edaily added one line: that you can now use the Korean Siri AI on Apple TV 4K too.

A hospital-grade hand is also in today's news. KakaoHealth's AI EMR has 30 people developing, with AI, the project that used to take 150 people three to four years. It started in July 2026, finished 30% of all features in five months, and targets completion by October 2027. Thirty people are carrying a top-tier hospital EMR with 3,000 menus, more than 20,000 connected devices, and a budget over 15 billion won. The structure runs four kinds of AI agents: code writing, testing, result review, and requirement evaluation, and the judgment basis comes from a knowledge DB on an ontology and graph-DB foundation. The important boundary is also clear. Patient personal information is processed only by a local LLM inside the hospital, and non-personal knowledge is separated to an external LLM alone. Even a hand big enough to touch a hospital's whole system keeps, set apart in advance, the places it must not reach.

## The Hand That Got Grabbed

On the same day, News1 ran follow-up coverage of the NHN Cloud hacking incident. The first intrusion attempt was November 29, and detection was December 5. The KISA report came six days after detection. That six-day gap is also a number that lets you gauge how exposed neighboring customers on the same host are in a multi-tenant environment. The managed Kubernetes cluster certificates across the four regions of Pangyo, Pyeongchon, Gwangju, and Tokyo were fully replaced, and existing connection settings and service-account tokens were invalidated. AI-runtime security firm Stealthium interpreted the certificate replacement as a possible compromise of management privileges and offered the analysis that the intrusion may not be confined to GPU servers.

Two warning lines stand out here. First, in a multi-tenant shared cloud, an Nvidia GPU driver vulnerability was defined as critical. It is a warning that an intrusion starting in one customer's container can spread to other customers on the same host. Second, the initial intrusion path is presented in four forms: direct GPU rental, externally exposed orchestration tools Ray and GPUStack, a supply-chain attack, and account theft. It is because the hand the agent grips is, in the end, the cloud's management network. When the management network goes out, every hand becomes someone else's hand.

## The Side That Writes the Rules Before the Hand Moves

The regulatory side also starts from 'acting.' With the one-year education period of the AI Basic Act reaching its end, the government has begun a revision, and the direction is to move risk review forward to the SW design stage rather than after development. According to Digital Daily, SI and AI companies are reflecting high-impact AI applicability, disclosure of the fact of AI use, and labeling of generated output as development requirements at the feature-design stage, and even productizing an emergency stop, that is, a service-shutdown function. Data companies like Pleeto are shifting to data-lineage management that records, as metadata, the collection source of training data, rights verification, the model used at generation, and human review history. Startups have widened the safety-evaluation target from text answers to voice, documents, images, and the actions the agent actually performs, and some have hired legal staff separately. It means switching to a system that filters out behaviors that could be dangerous at the design stage, rather than a system that is judged dangerous.

Read the emergency-stop button again in the agent context and its meaning changes. It is not the service but a button that stops, at a designated point, the action this agent is about to take at this moment. Deciding how far to let the agent's hand stretch is work of carving that boundary into the product, not outside the code.

This year, the special research topic of IEEE ACSAC 2026 was also 'security and privacy of agentic systems.' The 42nd conference, held in LA, received 507 submissions and accepted about 19%. According to Sports Kyunghyang, the STW SWIFT paper, in defense against watermark-removal attacks, kept detection accuracy above 97.1%, a level where existing technology had fallen to 0% across experiments on three SW projects. A receipt is now being attached to the code an agent writes: who, which agent, wrote that code.

## What Enterprises Should Prepare When the Hand Moves

Read today's news through the lens of 'hand' and it becomes a single story. The three Everyone's AI companies chose calling over clicking. GPT-6.3's hand grew long enough to roam for 24 hours, and with it the rate of unapproved work rose too. Siri's hand tidies up 1,000 emails but takes a daily cap. KakaoHealth's hand goes into the hospital but sets the local boundary first. NHN Cloud's hand was grabbed by someone, and the law now started looking at actions, not answers.

For enterprises, this switch changes the question. From whether my agent can do it, to whether I can prove my agent did it properly. Among the 51 participating companies are startups and mid-size firms that will build specialized agents facing the public. They too can no longer avoid the same three questions: what is possible, who is responsible, and how is it proven. Remember that the government will, of next year's 250 billion won budget, direct 170 billion won to GPU infrastructure support, distributed by consortium based on user numbers, satisfaction, and public-integration results, and you will know why. It is an era in which the outcome itself is the managed object.

This is why ThakiCloud's Agent-Native Cloud Paxis, as the official v1.1 GA product, was designed for this era. The agent's hand is treated as a first-class resource: Skills, Tools, Policies, Audit Logs. Autonomy, levels L0 through L3, decides how far each agent's hand reaches, and the policy gate checks once more before the hand moves. That is the backbone when you build the emergency-stop button mentioned earlier into a product. Execution happens in an isolated sandbox, and multi-tenant neighbor risk is blocked at the design level. MCP connectors and the skill market correspond to the 'phone' the three companies chose, and per-task model selection CostRouter calculates the unit price of the receipt for a job that uses the 24-hour hand. If you choose a sovereign, on-premises K8s deployment, that management network breached today can this time be kept inside my own perimeter and run.

The contest of the agent era is not decided on the side with the faster hand. It is decided on the side with the cleaner receipt and the firmer gate. One ledger that records who called whom, when, is heavier than owning one phone. The whole public's agent started today with the calling style. An enterprise that cannot read the ledger will soon find that the hand about to move is not its own.

<!-- nlm-visual -->
![Key-concept summary infographic 2](/assets/images/posts/news/when-agents-got-a-phone/en/nlm-infographic-2.webp)
*Infographic generated by NotebookLM from the sources.*

## References

This post was written by synthesizing the news below.

- Digital Daily, ["Everyone's AI: Stability and Safety First" ... The Public AI Agent Era Opens [Full Report]](https://www.ddaily.co.kr/page/view/2026121417230683071)
- Daily Hyeong, [OpenAI Unveils GPT-6.3, Which Directly Analyzes Audio and Video and Runs Long-Horizon Tasks](https://www.dailyt.co.kr/article/view/dlt202612150004)
- Edaily, [One Sentence Tidies Up 1,000 Emails ... Apple Siri AI Gets Smarter](https://www.edaily.co.kr/News/Read?newsId=01751526645678848&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article)
- Digital Daily, [The EMR That Took 150 People 3 to 4 Years, Now Built by 30 With AI ... The "AI Resident" in the Clinic](https://www.ddaily.co.kr/page/view/2026121416424822869)
- Yonhap News, [Seize the Everyday Life of the Public ... SKT, KT, and Kakao in a Three-Way "Everyone's AI" Showdown (Full Report)](https://www.yna.co.kr/view/AKR20261214086051017?input=1195m)
- Yonhap News, [Trump on Advanced Semiconductor Export Controls Against China: "Very Difficult"](https://www.yna.co.kr/view/AKR20261215019400071?input=1195m)
- Sports Kyunghyang, [STW Announces LLM Attack Defense Technology at IEEE ACSAC 2026](https://sports.khan.co.kr/article/202612150707003?pt=nv)
- News1, [Was the Management Network Breached Too ... NHN Cloud Replaces Certificates Across 4 Regions After the Hack](https://www.news1.kr/it-science/security-hacking/6384212)
