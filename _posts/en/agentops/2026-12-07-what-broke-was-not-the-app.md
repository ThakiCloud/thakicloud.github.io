---
title: "What Broke Was Not the Application"
excerpt: "The NHN Cloud Gwangju region hack and the Pyeongchon public-sector cloud DDoS attack. Their common thread is not a single vulnerability but the scope it can spread through, the blast radius. In the agent era, 'safe execution' becomes a first-order requirement."
seo_title: "What Broke Was Not the Application: Cloud Security and Blast Radius in the Agent Era"
seo_description: "The NHN Cloud GPU driver breach, the public cloud DDoS attack, and the response from KISA and the government. In the age of AI agents, what enterprises must prepare is not a patch but a governance layer."
date: 2026-12-07
last_modified_at: 2026-12-07
lang: en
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
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/what-broke-was-not-the-app/"
---

## 5:25 a.m. in Gwangju

5:25 a.m. on November 29, 2026. That is the time DailySecu recorded as the first intrusion into the NHN Cloud Gwangju region. The starting point of the intrusion was an Nvidia GPU driver. That single detail makes this more than a routine hack story. The GPU driver is the layer that runs with the deepest privileges between the operating system and the hardware. Once it is opened, every container and virtual machine on top of it is effectively exposed. Containers in the Gwangju region were compromised, and malware installation was confirmed. Then the important part follows. Signs of external communication were found on some customer instances belonging to the compromised hypervisor. The intrusion did not stay with a single customer. It had spread to customer instances that share the same underlying layer.

NHN Cloud is providing affected customers with individual breach notices and response guidance, and it has recommended checking communication history against two external IP addresses, 84.32.70.155 and 66.165.226.43. It has also filed a breach report with KISA. No personal data leak has been confirmed, but the full scale of the damage and the specific vulnerability that was exploited have not yet been disclosed.

A week later, on December 5. This time a DDoS attack hit the public-sector cloud in Pyeongchon, South Korea, the KR2 region, temporarily taking down access to the cloud management console and API communication. The nature is different, the gap is one week, and the operator is the same. There is more to look at closely. NHN Cloud is also the operator building and running the national AI data center. This incident puts the safety of AI research and development infrastructure itself under the magnifying glass. What remains is a structural question.

## What Broke Was Not the Application

In a traditional cloud environment, even when an application vulnerability is exploited, the damage generally stays within that application and its tenant. Isolation does its job. But in a GPU cloud, the story is different. The driver and hypervisor layers are spaces shared by multiple workloads. Once an underlying layer is opened, the damage naturally crosses a single customer's boundary.

AI workloads make the variable even larger. GPU clusters and containers run at high density on top of a small number of shared physical layers. The structure puts multiple customers on one physical server and multiple sessions on one container host. The more that is shared, the larger the scope becomes. That is also why the warning that a compromised hypervisor can ripple into customers' virtual server security keeps repeating.

The patch cycle tells the same story. An application vulnerability can be patched relatively quickly by each customer's development team. A driver or hypervisor vulnerability, by contrast, is an area the vendor must handle. During the time until the patch lands, every customer on the same host shares the same risk. A patch cycle that used to end in a few days has become a core variable of security. When an incident breaks open during that gap, the measure that decides the damage is the scope.

So in this incident, 'finding every sign of external communication across customer instances' becomes the most important response action. The weight of the question has shifted from 'did it get in' to 'how far did it spread.' The measure of trust in the cloud changes along with it. It is less about how fast a patch is applied and more about the ability to design how far damage propagates when a single point opens. The security question is now 'can you control the scope.' The structure in which a vendor's security quality becomes a customer's risk is the reality of the GPU cloud right now.

## Attacks Are Agent Native Too

With the full context, it is hard to read this incident as one company's bad luck. According to a Google threat intelligence report cited by Asia Today, attackers are using large language models and multiple AI agents to find vulnerabilities and to carry out the whole path from vulnerability discovery to live attack automatically, with no human involvement. The path from 'finding the hole' to 'using it' has been automated by agents.

For an attacker, nothing changes the cost structure more than this. What used to require rare skill and long hours is now a repeatable process. Once a built attack pipeline starts running against multiple targets, the problem left to the victim is 'how long can you hold the gap between patches.' The moment attack speed overtakes the patch cycle, defense can only be designed by scope.

For a defender, the implications of this change are large. When an agent runs the entire path without human intervention, the window of time an incident leaves a trace shrinks too. That is why 'can you prove what ran where and when' rises to a precondition of incident response. An organization with no system for leaving traces becomes powerless faster as attacks get faster.

The government's response points the same way. The Ministry of Science and ICT has announced a '2027 Cybersecurity Data Acquisition and Supply Support Program,' with applications open from December 4 to the 4th of the following month. KISA, the dedicated agency, will put in a total of 45 billion won of government funding by the end of next year to acquire, process, and build security data. The core is making the data a public asset. Once threat intelligence optimized for the Korean environment accumulates, a self-reliant defense system that reduces dependence on foreign models becomes possible. In September, a Naver Cloud consortium was selected as the operator for a 'cybersecurity-specialized AI foundation model' and is proceeding with development. On top of that, KISA plans to release a common security model for physical AI at the end of December.

It means that if attacks are agent native, defense must be agent native too. In a situation where both sides are automated at the same time, defense watched by human eyes cannot keep up physically.

## The Scope of Spread Decides the Size of the Damage

In this flow, KISA's numbers read with unusual weight. KISA finished building regional information protection support centers in all 16 provinces of South Korea in 2026, and next year it begins rolling out a domestic AI-based security service, SECaaS. The structure is a combination of domestic cloud, security solutions, and a security-specialized AI model. The program announcement is in the first quarter of next year, and service is expected to be available from June or July. For small and medium businesses that had to defer security spending altogether because of expensive solutions and scarce specialists, a path to raise their defense level through a subscription model opens up.

The part that draws the eye is the simulated penetration test. After introducing AI agent penetration testing, the number of valid vulnerabilities found per company more than doubled, from 3.3 to 6.9. If agents find twice as many holes, then by the same logic an attack that uses twice as many holes becomes possible. In a world where the attack side is automated, the variable that decides the size of the damage is, in the end, the blast radius, that is, the scope it can spread through.

Operationally, scope is a bundle of concrete tasks. Separating the GPU region from the general network, isolating by customer, catching the moment external communication begins. The two IP communication history checks that NHN Cloud recommended in this incident are, in the same vein, a drill in checking the outer edge of that scope.

So where are the blind spots right now? According to KISA's information protection survey, only 28.8% of small and medium businesses with 10 to 49 employees have a dedicated information protection organization. Forty-one point four percent of companies do not respond even after experiencing a breach. Compared with 92% for large companies with 250 or more employees, that is a gap of more than 60 points. Attacks are becoming automated, and defense is still half manual.

## Sovereignty Is Now an Operating Constraint

If this problem is not only a Korean story, its weight grows. On the stage of GITEX GLOBAL 2026 in Dubai, where more than 6,000 companies from around 80 countries gathered, an IBM survey left a meaningful number. Seventy-four percent of UAE executives said meeting per-country data residency and sovereignty requirements was difficult. Eighty-eight percent said changing the AI vendor or model was difficult.

The two numbers show the same theme from different angles. The 74% is the question of 'where to put the data,' and the 88% is the question of 'can you switch that stack at any time.' If you look at sovereignty only as a question of data location, the 88% goes one step further. Once the stack itself becomes locked in, sovereignty becomes a question of loss.

Sovereignty is no longer a slogan in an export contract. It is a daily operating constraint. Where the data sits, which model runs, and when you can change it. These questions have become questions of operability. The debate over data location and control of the execution environment becomes clear only after a security incident breaks. On the day a DDoS hit the Pyeongchon public-sector cloud, that clarity was confirmed again. Sovereignty is not only a question of where the data is placed, but also of whether the service keeps running tomorrow. The same conversation is already happening in domestic finance, public sector, and defense settings where data sovereignty requirements are strict.

## The Day 'The Right to Stop' Became the Platform's Native Language

So what must a company preparing to operate agents have in place? The answer is to build governance. Before you raise an agent's autonomy, three things must be the platform's native language, that is, first-class resources. First, an autonomy-level governance that sets how far the agent can act on its own. Second, a structure in which a policy gate stops it at a given point and an audit log records the whole path. Third, execution inside an isolated sandbox that does not touch the shared layer.

This is the moment when 'the right to stop' and 'the record of traces' become first-class resources of the platform.

ThakiCloud's Paxis is the product at exactly that point. It is an agent native cloud at v1.1 GA, in the market as a formal service. Skills, Tools, Policies, and Audit Logs are managed as objects of the platform itself. The seats that answer the pain this incident exposed are already in place. For auditing there are audit logs and policy gates, for sovereignty there is on-premises K8s and ai-platform deployment, for safe execution there is an isolated sandbox, and for cost there is CostRouter, which picks the model per task. Autonomy is divided by governance from L0 to L3, and MCP connectors and the skill market provide the extension paths for execution.

The lesson the two incidents left today is that you raise autonomy only after you have secured the right to stop and the record of traces. On the day the blast radius becomes a first-order requirement, what we must build is not a bigger cloud but a cloud that can stop.

## References

This post was written by synthesizing the news below.

- Chosun Biz, [Over 6,000 Tech Companies Gather in Dubai: The Middle East Rises as a Battleground for the AI Industry](https://biz.chosun.com/it-science/ict/2026/12/07/5JKHLFPPHVGARHB4QENL4LFL5Q/?utm_source=naver&utm_medium=original&utm_campaign=biz)
- DailySecu, [NHN Cloud on Security Alert: Gwangju Region Hacked, Pyeongchon Public-Sector Cloud Hit by DDoS Attack](https://www.dailysecu.com/news/articleView.html?idxno=210011)
- Asia Today, [AI-Powered Cyberattacks Advance: Government Moves to Secure Security Data](https://www.asiatoday.co.kr/kn/view.php?key=20261206010002194)
- Chosun Biz, [KISA to Roll Out AI-Based Security Services to SMEs Next Year](https://biz.chosun.com/it-science/ict/2026/12/06/ATSNXOMOGBH3DAFHZWOY7EQSFQ/?utm_source=naver&utm_medium=original&utm_campaign=biz)
