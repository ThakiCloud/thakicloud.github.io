---
title: "Why Interoperability Is the New Lock-in"
excerpt: "Nvidia, Microsoft, OpenAI, and Notion have started setting a standard for agent data exchange. An exit door looks like freedom, but the side that writes the grammar is the lock-in. Today's news shows where the key is."
seo_title: "The Agent Standards War: Why Interoperability Is the New Lock-in"
seo_description: "We analyze the agent data interoperability consortium by Nvidia, Microsoft, OpenAI, and Notion, AWS's agent-first reorganization, and Cloudera's 2027 outlook on outcome verification. A governance lens laid on top of the pain points of enterprise AI operations."
date: 2026-12-08
last_modified_at: 2026-12-08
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
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/interoperability-is-new-lockin/"
---

A letter worth reading has been published under the name of the agent data interoperability consortium. It is surprisingly short. "We invite other companies to join. Even without joining the consortium, you can secure interoperability by using the API." The senders are four: Nvidia, Microsoft, OpenAI, and Notion, and Bloomberg first reported it on the 7th. It is easy to read as an interoperability story, but looking again, the direction of the sentences changes. Chips, operating systems and productivity platforms, foundation models, workspace software. Four companies in entirely different layers have started writing the "data exchange format" between agents together. That is a signal that the battlefield of the agent era is moving from "which model is smarter" to "who decides the common grammar." It is the first big tech alliance that spans the layers from chip to application, and it should be the fastest yardstick for gauging where the center of the post-MCP standards war is shifting. Let's read today's news through this one line.

## A Letter to the Non-Participating

Lock-in used to mean a state where you could not take your own data outside the vendor. Now the situation is different. The data agents accumulate is starting to exceed the amount people produce, and as the "user" inside the company changes from a person to an agent, how the data moves when agent A hands work to agent B is said to determine whether the business continues. The moment data flow moved from between people's work to between agents, "interoperability" became a precondition rather than a choice. The consortium is the first answer to exactly this question. And the answer the letter gives is "Use the API." The standard is open, but the grammar committee is closed.

Here the paradox of an interoperability standard shows itself. An interop standard can become not "freedom from a single vendor" but "dependence moved to the grammar committee." Lock-in starts the moment you can leave the vendor but cannot leave the grammar. That is exactly why today's title is "the new lock-in."

The standards war has a precedent. Since MCP, the protocol that connects models and tools, the assessment has emerged that the axis of the agent-layer standards competition is moving to data exchange between agents. The industry reads this as "the side that holds the standard monopolizes the fruits of the agent ecosystem." That is why an alliance covering the layers from chips to SaaS came out in the first place. It is not a standardization body but a business alliance wearing the face of a standard. And the fact that a letter was distributed stands out. The moment you publicly send out the invitation to join, "membership" becomes a choice, but "using the API" becomes the de facto default. Because the seat that sets the standard is where the next game will be won.

## The Super User Is No Longer a Human

At the same time, one cloud is rebuilding everything on the premise that "the user is an agent." CEO Matt Garman's keynote started from the point that "until now the main users of technology were people and software," and all five keynote speeches at AWS re:Invent 2026, held in Las Vegas from November 30 to December 4, were on the theme of AI agents. Everything from chips, data centers, databases, and security to the contract structure of the partner program is being optimized for "the new super user, the agent." The fact that in the exhibition hall the OpenAI, Anthropic, and Grok booths took up a size second only to AWS shows that the stage of competition is moving from "model performance" to "the platform that safely connects models to enterprise work." After going onto Bedrock in June, OpenAI became the fastest-growing model provider in less than six months, and CEO Sam Altman stated in an interview the goal of "releasing every future reasoning model on Bedrock the same day." The actual customer cases were filled with agents too. The PGA Tour announced "agentic production," in which AI pilots unmanned cameras to record the game, and F1 released a showcase analyzing sensor data with Bedrock agents.

Signals in the exact opposite direction came out in the same period. AWS and Anthropic announced that they will bring Claude into the customer's own data center. If the customer provides the space and the power, AWS deploys and operates Trainium and Nvidia GPU clusters, the network, and the security infrastructure. With a zero-operator-access design based on the Nitro v7 security chip, even AWS operators or the model provider cannot access prompts and responses, and they are not used for training. Initial customers mentioned include Turkey's Akbank, a Brazilian legaltech, and the state energy company Petrobras. Managed agents that run long, multi-step tasks are built directly in the customer's account, and tools, execution code, and session records are all stored in the customer's account. In other words, the flow of "moving into the cloud" by the standard and the flow of "bringing inside the wall" by sovereignty are progressing at the same time. The two directions look like a contradiction, but they are actually answering the same question. Where does the agent work, and who is responsible for that work?

## The Bill Is Coming

If the standard is the grammar, the cost is the bill. Cloudera's "2027 Enterprise AI Outlook" diagnoses this trend clearly. From the era of AI adoption to the era of outcome verification, the three tasks companies must cross in 2027 are AI operating cost optimization and data infrastructure redesign, redefining the role of human expertise, and AI and data sovereignty. The numbers are even sharper. Only 23% of global companies answered that AI creates value beyond what they invested, and 98% of companies have rolled back a deployment at least once because of failures, hallucinations, or unexpected behavior. In APAC, 89% of companies limited or redesigned use cases because token usage grew, and 26% stopped or canceled projects because of cost volatility. And yet only 19% of companies worldwide systematically monitor token and inference costs. The flow of data moving inside the wall is not an observation but a reality.

The slope is steeper in Korea. Domestic companies that answered they increased AI investment compared to a year ago are 72%, above the global average of 55%, and companies spending more than one million dollars a year on AI are 49%, nearly double the global figure of 28%. It is a market that spends more money while proving less outcome. The bigger the investment, the bigger the burden of "proof," and the era of outcome verification that the Cloudera outlook describes is exactly the era of systems that manage this burden. In the end, enterprise pain converges on four points. Can you see the cost, can you trust the execution, can you leave an audit, and does the data stay inside your own place.

## Korea's Two Answers

Korea is writing two answers at the same time. One is "the public first." The national AI service, called "모두의 AI" at home and "AI for All" abroad, will launch on the 15th, one week from now. It provides a general-purpose chatbot and life-oriented AI agents, and SKT's "Aidot All," Kakao's "Toktok Bosu," and KT's "Iyum Cube" stand under a common brand. Deputy Prime Minister Baek Kyung-hoon declared on December 1 at the State Council meeting to "secure 90% or more of the paid version's performance," and the Ministry of Science and ICT calls this "the last mission of the year." The foreign press is watching too, naming as competitors not only ChatGPT, Gemini, and Claude but also Pickle, the US agent startup by a Korean founding team.

The other is "enterprises verify." In a survey by the Korea Industrial Intelligence Association, about 93% of 1,005 companies across 13 manufacturing industries are at the stage of considering AX adoption, and the three telecom carriers are reorganizing their organizations around agents. SKT merged its MNO and AI CICs and set up an AX promotion headquarters, and KT split its AX business headquarters into the platform and the solution sides, concentrating platform functions like "Token Factory." LG U+ reorganized its enterprise division around the AI Platform Business Division, which handles AI agents, sovereign AI, and token services. KT is already supplying 7 domestic and overseas models to the global model distribution platform OpenRouter, and has processed a cumulative 500 billion tokens and 60 million model calls in one month. The contract structure is interesting. It is a separate contract from the domestic AI companies, and the models run on KT AI infrastructure to provide inference services to overseas developers. If OpenRouter users do not specify a provider, they are routed automatically by price, response speed, and stability. In this channel, inference performance and unit price are literally market share. LG CNS disclosed a 234.9 billion won GPU contract on the ExaOne training infrastructure, for about 34 months. Popularization is speeding up while verification is slowing down. If the public uses agents first, the companies behind them have to answer the question of "who is responsible for our agent." That is where the standards war drills deepest.

## The Door and the Key

If you organize today's news through a single lens, this picture comes out. What the consortium is building is an exit door. Under the name of "interoperability," it sells the promise that you can leave any vendor. But the door's specifications, the lock, and the management rights are written by the four-company alliance. The essence of the new lock-in is "in whose language do you leave." Companies that truly protect freedom stand one step above the grammar, and have the governance to decide for themselves which agent does what, with what authority, recorded how, and how. No matter how much the standard wavers, that layer remains inside the company.

Here I will bring out Paxis. Paxis is ThakiCloud's Agent-Native Cloud, a platform that has already shipped as official product v1.1 GA. It implements the "governance above the grammar" described above as a first-class resource. Skills, Tools, Policies, and Audit Logs become objects of management and audit inside the platform, and autonomy is staged from L0 to L3, so that every time an agent crosses a boundary, it passes a policy gate and leaves an audit log. Execution happens in isolated sandboxes, and it connects with the external ecosystem through MCP connectors and a skill marketplace. Because it runs on sovereign or on-premises K8s, the key to that door of "bringing inside the wall" also becomes the customer's. And CostRouter chooses a model for every task, so you do not have to guess where the bill flows.

This is not a statement that you must take sides in the standards war. It offers the answer to the question of who holds the key to the exit door built by the lock-in side. The four-company alliance sets the grammar, and the sentences become common. But cost, audit, sovereignty, and responsibility for execution cannot be common. The real super user is on the side that sets and records the agent's authority. It is fine to leave the door open. The key must stay in our hands.

## References

This post was written by synthesizing the news below.

- SBS Biz, [Nvidia forms AI agent data interoperability consortium with Microsoft and OpenAI](https://biz.sbs.co.kr/article_hub/20000351318?division=NAVER)
- Hans Economy, [Kakao unifies math and coding power...advances AI model integration technology](http://www.hansbiz.co.kr/news/articleView.html?idxno=891321)
- Digital Daily, [[AWS re:Invent 2026] The super user has changed...AWS, from chip to contract, for agents](https://www.ddaily.co.kr/page/view/2026120715575768767)
- Metro Newspaper, [AWS, Anthropic expand cooperation...support running "Claude" in customer's own data center](http://www.metroseoul.co.kr/article/20261207500528)
- Consumer Times, [NAND prices fall for the first time in 23 months...SSDs still expensive](https://www.cstimes.com/news/articleView.html?idxno=730936)
- E-Daily, [Vice Minister Ryu Je-myeong discusses AI legislation and safety with the Polish House of Representatives](https://www.edaily.co.kr/News/Read?newsId=03722806645676224&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article)
- Global Economic, [Three telecom carriers set up and reorganize AX organizations...each takes its own direction](https://www.g-enews.com/view.php?ud=2026120713311872793d7a510102_1)
- Voice of the People, [KT expands overseas channels for sovereign AI models...results of entering the global distribution platform](https://vop.co.kr/A00001697936.html)
