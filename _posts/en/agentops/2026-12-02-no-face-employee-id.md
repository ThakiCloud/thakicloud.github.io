---
title: "No Face, But an Employee ID"
excerpt: "AWS has unveiled a control system that assigns an AI agent an identity, in other words an employee ID, and applies internal audit to it. At this year's re:Invent, where the autonomous security Continuum and the first open model, Amazon Aego, appeared on the same stage, we walked through the hiring process and people management of the agent era using today's news."
seo_title: "AWS Gives AI Agents an Employee ID: The People Function of the Agent Era"
seo_description: "AWS unveiled agent identity and internal audit, the autonomous security Continuum, and its first open model, Amazon Aego, all at once. Through today's news, we looked at how people management changes in the agent era and where Korea's new-hire agents will begin their work."
date: 2026-12-02
last_modified_at: 2026-12-02
lang: en
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agent-governance
  - ai-identity
  - aws-reinvent
  - agent-native-cloud
  - ai-security
  - enterprise-ai
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/no-face-employee-id/"
---

A first day on the job is always similar. You get a badge in the lobby and open an account at the IT desk. You begin by walking through the process of being granted just enough access. The badge is proof that you belong, and the access quietly decides how far you can go.

This year's AWS re:Invent opened an assignment process for unfamiliar new hires. According to Yonhap News, AWS unveiled a control system that assigns an AI agent an identity, in other words an employee ID, and applies internal audit to it. The same stage also brought the autonomous security service Continuum, the first open-weight model Amazon Aego, and a top executive's declaration on redesigning infrastructure, all at once. Each announcement looks different on the surface, but one question runs beneath them: what does people management look like in the agent era?

![The faceless employee ID, and the record that begins beneath it](/assets/images/no-face-employee-id-hero.webp)
*A visual metaphor for the article's key idea. A spotlight falls on an ID badge with no photo and no face, and behind it runs a stream of recorded light that begins the moment the badge is issued.*

## The Employee ID Is the Start of the Log, Not of Belonging

What surfaces first is a dilemma. An agent is not a program you deploy and leave alone. Even when the success rate of each step is high, the overall success rate drops sharply across a multi-stage pipeline, and if a human approves every step, the efficiency an agent brings disappears. The setup lets you neither simply hand over the work and wait nor keep a human's hand in the loop at all times. As AI agents move in enterprise work beyond a simple chatbot into autonomous actors, this "trust problem" rises as the core bottleneck to adoption.

AWS's answer comes in four parts: identity (IAM), rules (Greenlight), audit (Assurance), and cost (Bedrock Gateway). The employee ID owns who is acting, the rulebook owns what can be done, the internal audit owns what was done, and the cost manager owns how much is spent. The four areas are split into four cloud-native services and delivered at the same time. Microsoft and Google are preparing similar capabilities, but AWS is the first to make all four areas services at once.

This is where the key point lands. For a human employee, the ID is proof of belonging and audit is the exception. There is one review a year, and the time in between is a time of trust. For an agent, the ID is the start point of the log. From the moment identity is issued, the range of action is bound by rules and every operation is recorded. The order used for people, "trust first, review later," does not apply to this new hire.

In Korea, the same thing arrives more urgently. The finance, public, and manufacturing sectors already carry compliance duties such as internal audit, the Personal Information Protection Act, and the three data laws. The governance requirement to prove "who did what, whether any rule was broken, and whether cost is under control" is arriving at the same time agent pilots expand. This is exactly where AWS's four services offer a direct answer.

```mermaid
flowchart TB
    S["An 'employee ID' issued to the agent<br/>Identity = the start point of the log"]
    S --> D1["Identity, IAM<br/>Who is acting"]
    S --> D2["Rules, Greenlight<br/>What can be done"]
    S --> D3["Audit, Assurance<br/>What was done"]
    S --> D4["Cost, Bedrock Gateway<br/>How much is spent"]
    D1 --> L["From the moment of issuance<br/>the range of action is bound by rules<br/>and every operation is recorded"]
    D2 --> L
    D3 --> L
    D4 --> L
```

*Figure. AWS's agent control system. The moment the ID, that is the identity, is issued, the four domains are delivered as cloud-native services at the same time and every operation is recorded.*

## The Security Guard Is an Agent, Too

If the new hire is an agent, security has to move at the same speed. Continuum is the autonomous security service that came up as a major item on the second day of re:Invent. Combining the latest frontier models, it runs detection, prioritization, verification, and response at "machine speed." The reason is not hard to see. The speed at which AI models find software vulnerabilities has jumped, and the time from finding a vulnerability to exploiting it has shrunk from hours to minutes. When attacks become agentic, the security that watches agents has to run at machine speed, too.

Gartner forecasts that by 2028, agentic AI will be included in 33% of enterprise software. The same firm predicts that more than 40% of agentic AI projects will be canceled by 2027. It is a double outlook where adoption and cancellation arrive at the same time, and the variable that separates the two is governance.

This is where shadow agents appear. The faster agentic AI is adopted, the wider the gap through which unregistered agents can slip into the enterprise environment. The value of the employee ID system, that is, of identity assignment, shows up exactly in filling that gap. The fact that thousands of customers, including IBM, Informatica, and Robinhood, already use Continuum means the market is not waiting for an answer to this question.

## The New Blueprint the CEO Drew

At the same event, Herald Business reported that the AWS CEO declared a redesign of infrastructure for the age of AI agents. It is a declaration that the design premise is shifting from "an environment where people use the system directly" to "an environment where the agent becomes the system's main user." The traffic patterns and loads that agents create differ from the assumptions of existing systems, so they presented design for peak load and hardware-isolation-based security innovation at the same time. A diagnosis came with it: the weight of semiconductor demand is moving from training to inference.

Numbers from the floor made this blueprint concrete. According to a field report by GDNet Korea, 60,000 people attended re:Invent and partner booths reached 450. Herald Business reports that this is the moment when the race among the global Big 3 clouds to secure infrastructure for the agent era has fully begun. AWS is running a dual strategy: it secures its own AI silicon, Trainium and Graviton, alongside NVIDIA GPUs. That includes a 10x performance gain in Trainium4 and the added securing of 2 million NVIDIA GPUs. Add a multi-model strategy that puts OpenAI and Anthropic models all on Bedrock, and the three-axis competition structure of the AI cloud market, "infrastructure + model + agent," becomes clear.

## The New Hire's Work Tools Change, Too

The tool the new hire holds, that is, the model, is also being redesigned on the agent's terms. AWS announced its first open-weight model, Amazon Aego. According to IT Daily, the key driver behind releasing an open model was to ease concerns about the security and regulatory risk of Chinese-made open models. It integrates immediately with major coding tools such as Claude Code and Codex, and when run on Trainium3 in Bedrock it offers an output speed of more than 400 tokens per second and pricing of $1 per input and $3 per output per 1 million tokens. On AWS's own evaluation, it is 3.5x faster in work speed and about one-tenth the cost compared with Opus 5.5.

NVIDIA is moving in the same direction. It announced a "disaggregated AI inference" partnership with the competitor Cerebras, opening a structure that separates prompt processing (prefill) and token generation (decode) onto different optimized hardware. According to ETNews, NVIDIA vice president Ian Buck said "AI agents are driving demand for faster, newer inference workloads." Cerebras CTO Sean Lee added, "Inference models generate more tokens and agents carry more context at each step," so the hand of the tool and the shoulder of memory are both being recut to the size of an agent.

The concrete structure is worth noting as well. NVIDIA links the prompt processing of GB300 NVL72 with the token generation of Cerebras CS-3 over RoCE to form a unified inference system. That is the backdrop for the rising multi-architecture inference paradigm that lowers dependence on a single vendor. The Korean branch is in the same article. NVIDIA is building a "Korean-style AI data center" where a domestic NPU pairs with NVIDIA GPUs, in collaboration with Rebellions and SK Telecom. The goal is to bring in a next-generation NPU in 2028. It has also entered AI model development with Naver, and the Nemotron 4 open model targets up to 5x throughput gains on coding, math, and multilingual benchmarks.

## Where Korea's "Agent New Hires" Work

Where do agents with an employee ID begin work in Korea? The answer is already laid on top of policy documents.

The Financial Services Commission will, using the National Growth Fund as its axis, supply more than 10 trillion won a year to the AI industry and infrastructure, and it will substantially revise the network-separation and data rules that blocked AI transformation in finance. According to Newsroad, AI is redefined not as a cost-cutting tool but as a new growth engine for the financial industry. For financial firms with strong security capability, it is even pushing to lift the rule that physically separates internal and external networks. Reviewing the creation of a payment-instruction business and adopting a zero-trust-based security paradigm are bundled into the same package.

Easing network separation is not a simple rule tweak. It creates the institutional precondition to move the financial data and systems that stayed in closed networks onto cloud and AI infrastructure. The growing demand for AI data centers and GPU infrastructure happens on that precondition. In areas where data sovereignty matters, demand for private and on-premise cloud and for sovereign AI is likely to expand together. AI-agent-based financial transactions move past a chatbot that stays at guidance and search into the stage of actually performing financial work, and a joint public-private AX push plan sets up demonstration, rule improvement, and a discipline system for authority and responsibility at the same time. That is the picture Digital Today laid out.

The government's "AI for Everyone" also targets a release on the 15th. President Lee Jae-myung has held up "data dividends instead of merely free." The more you use the AI, the more training data accumulates, and in return you get points that can be converted to local currency. According to Mega Economy, three consortia of SKT, Kakao, and KT are moving toward a 5-million-user target this year, and by the end of 2027 they will advance to "a finished AI agent that handles administrative and daily tasks in a single chat window." Forty-six public AI tasks, such as health management, national-tax counseling, and patent search, link to this service.

The edge of the closed network has opened as well. Hanwha Systems won a super-large defense AI project and is developing a defense-only AI platform that runs in a closed network separated from external networks. Naver Cloud and NHN Cloud joined the consortium. It is a contract following the 2025 win on the performance improvement of the US-Korea combined command, control, communications, and computers system (AKJCCS), so it carries different weight in covering the chain from upgrading existing systems to intelligentizing next-generation command and control. That is what TheElec relayed. The Korea Credit Guarantee Fund (KODi) is also applying a generative AI business-support platform within the year, moving to a hybrid model where AI performs the work and a human verifies it. That is from Asia Economy. Finance, public sector, defense. Agent hiring is beginning at the seats where audit and sovereignty are most strongly attached.

## The People Manual to Write Before Hiring

The message re:Invent leaves compresses to one line. An agent is no longer a tool; it is a "new hire." So the question has moved from "will this work?" to "how do we manage this?"

The people manual for human employees and the one for agents are entirely different. What you give a person is trust and one review a year. What you give an agent is a policy gate before action and a complete log. The range of movement is divided by autonomy level, execution happens inside an isolated sandbox, and connection to existing systems is allowed only through standard connectors. This difference is not a matter of caution; it is a matter of design premise.

ThakiCloud's agent-native cloud, Paxis, has already drawn that people manual as a product. In Paxis, released as the formal product v1.1, the skills, tools, policies, and audit logs an agent uses are managed as first-class resources rather than buried inside the application. The autonomy levels from L0 to L3 are governed so that each agent's range of movement is set, and every action passes through a policy gate and is left in the audit log. Execution happens in an isolated sandbox, and connection to existing systems is handled by MCP connectors and the skill marketplace. In environments that demand sovereignty, such as Korea's finance, public, and defense sectors, it enters as a sovereign, on-premise K8s form, and the cost question of "which model for which task" is answered by CostRouter.

The new hire has no face, but it has an employee number. And that number, unlike for a human employee, means it has never once existed without a log. The company that writes this people manual first will set the order of the agent era.

## References

This article was written by synthesizing the news below.

- ETNews, [NVIDIA Announces a "Disaggregated AI Inference" Partnership With Competitor Cerebras](https://www.etnews.com/20261202000005)
- GDNet Korea, [[Field Report] From AI Chips to Humanoids: On the Ground at AWS re:Invent](https://zdnet.co.kr/view/?no=20261202070852)
- IT Daily, [[AWS re:Invent] AWS Unveils Its First Open Model, Amazon Aego, to Take Aim at the Agent Market](https://www.itdaily.kr/news/articleView.html?idxno=243373)
- Money Today, [NVIDIA, After Rebellions, Forms an Alliance With a US Competitor; Developing AI Models With Naver](https://www.mt.co.kr/tech/2026/12/02/2026120207281952913)
- Digital Today, [AI-Agent-Based Financial Transactions in Full Swing: A Joint Public-Private AX Push](https://www.digitaltoday.co.kr/news/articleView.html?idxno=719702)
- Herald Business, [AWS CEO: Redesigning Infrastructure for the Age of AI Agents](https://biz.heraldcorp.com/article/10956002?ref=naver)
- Asia Economy, [KODi Speeds Up AX, Applies a Generative AI Business-Support Platform Within the Year](https://view.asiae.co.kr/article/2026120116502698128)
- TheElec, [Hanwha Systems Wins a Super-Large Defense AI Project](https://www.thelec.kr/news/articleView.html?idxno=66187)
- Newsroad, ["AI Writes the New Rules of Finance": The Financial Services Commission Puts Out 10 Trillion Won a Year and Eases Network Separation](http://www.newsroad.co.kr/news/articleView.html?idxno=68782)
- Mega Economy, ["AI for Everyone" to Launch on the 15th: President Lee Jae-myung, "Data Dividends Instead of Merely Free"](https://www.megaeconomy.co.kr/news/newsview.php?ncode=1065567175960127)
- Yonhap News, [Countering AI Hacking With AI: AWS Reveals New Features of Its Autonomous Security Continuum](https://www.yna.co.kr/view/AKR20261202007300017?input=1195m)
- Yonhap News, [Agents Get an "Employee ID" and Internal Audit: AWS Reveals an AI Control System](https://www.yna.co.kr/view/AKR20261202005700017?input=1195m)
