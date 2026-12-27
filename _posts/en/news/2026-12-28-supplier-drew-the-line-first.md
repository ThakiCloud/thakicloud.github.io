---
title: "The Suppliers Drew the Line First"
excerpt: "In under three weeks, Anthropic, OpenAI, and Google each attached a decryption safeguard to their latest models. Anthropic gave up pretraining research as well, and China answered with a no-Claude license. Here is the account of three weeks that broke open as a supply cut before the restriction ever became a norm."
seo_title: "December, When the Suppliers Drew the Line First: What Model Self-Limits Leave Behind | ThakiCloud Tech Blog"
seo_description: "Decryption safeguards on three new frontier models in three weeks, the MITNC license, shadow AI and unauthorized agents, and the baseline security requirements arriving in 2027. An analysis of the trend in which suppliers start narrowing their own usage scope, read through the Paxis lens."
date: 2026-12-28
last_modified_at: 2026-12-28
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agentic-ai
  - ai-governance
  - model-safety
  - shadow-ai
  - ai-compliance
  - agentops
  - thakicloud-paxis
categories:
  - news
lang: en
canonical_url: https://thakicloud.com/tech-blog/en/news/supplier-drew-the-line-first/
---

Overlay the articles from this closing week of 2026 and one sentence keeps repeating. Something became possible, and then something stopped being allowed. The vocabulary of adoption discussions has tilted away from performance and toward scope.

## Three Lines in Three Weeks

According to Maeil Business Newspaper, Google DeepMind began applying decryption safeguards on December 27 to Carbon and Neon, the latest Gemini models. The blocked items come down to three lines. Decrypting widely used cryptographic schemes, weakening the mathematical assumptions an encryption rests on, and closing the gap between complexity classes.

The point is not the individual decision but the speed. Anthropic barred Claude from decryption work on December 8, OpenAI followed on December 17, and Google closed it out on December 27. In under three weeks, three frontier models ended up with restrictions pointing the same way. Choices that had been scattered and one at a time landed all at once, looking like a single standard.

The trigger came from outside. On December 2 the U.S. National Security Agency, the Cybersecurity and Infrastructure Security Agency, and the White House Office of the National Cyber Director published a joint advisory, and eight companies signed on, among them Amazon, Apple, Cloudflare, Microsoft, OpenAI, and Oracle. Cloudflare moved its full transition deadline from 2029 up to 2027, two years earlier.

## The Allow List Is the More Precise One

Read only the restrictions and this trend looks like over-regulation. But the same reporting also writes out what stays allowed, and that list is the more precise of the two. Porting post-quantum cryptography code for defensive purposes stays allowed, and so do security vulnerability checks, textbook-level cryptography education, and mathematics proofs.

The distinction is not simply between breaking ciphers and learning them. There is also the observation that the blocked scope reaches into the computational theory and mathematics research that encryption is built on. Where to set the boundary of empirical inquiry is the disputed point. The false positive problem of wrongly blocking a legitimate request remains as well.

Anthropic went one step further. On December 18 it announced a safety measure that blocks the use of large language model pretraining research starting with the next generation Claude Opus model, and three days later on the 21st it shipped Opus 5.6. A company standing in the middle of the performance race gave up part of its own model's usage area first.

## The Counterargument: Isn't This Just a Safety Norm Becoming Normal?

One counterargument deserves a direct answer. Applying safeguards is the industry maturing, and a supplier defining the usage scope of its own product is a legitimate right. That view has its logic. The direction of the restriction is security, the parties involved point at the same place as a government advisory, and nobody has measured the revenue impact on any individual company yet.

Even so, there is a reason these three weeks are hard to let pass. The rupture came through the license before the restriction became a norm. According to Seoul Economic Daily, the Chinese startup Starlux published the source code of its reasoning engine Starlux Prism v1.1 on December 24 and adopted the MITNC license, which forbids data collection, model training, and model evaluation by Anthropic and its affiliates. It is the name for an MIT license with a no-Claude clause attached. Incluzion AI, the Ant Group unit behind the tabular data foundation model Refine-ICL-2, picked the same license.

A line drawn on the grounds of safety got reinterpreted elsewhere on the grounds of supply stability. One side drew the line holding moral legitimacy, and the other side moved outside the line holding procurement risk. The same event split into two legitimate arguments.

## Work Moves Around the Line Too

When restrictions grow, the requests do not disappear. They change path.

The evidence is in the Genians Security Center's five cybersecurity threats for 2027, as compiled by Yonhap News. Number one is the spread of AI autonomous hacking, and number three is the spread of shadow AI and unauthorized agents. The attacks come from outside while authorization inside is empty. As multi-agent setups that split reconnaissance and vulnerability discovery into separate roles multiply, attack speed and scale grow, and the time from vulnerability disclosure to first exploitation keeps shortening. Ransomware damage reports in the first half of the year rose about 77% from the same period last year, and the attack surface moved past financial systems into refrigeration and freezing control equipment, producing at least 15 fires across roughly 700 French distribution facilities. The boundary between information technology and operational technology is no longer a line on a diagram. That is why identity security companies argue that AI agents should be treated as independent identity subjects, on the same footing as a person or a machine, with permissions and responsibility managed separately.

Scale confirms it. In the domestic AI assistant landscape compiled by the Digital Daily series, Pickl was hit by more than 500 attacks between November 8 and 12, and at peak prompt injection attempts came roughly once every 44 seconds. Korea Internet & Security Agency data shows that account takeover was the largest category at 49.6% among breach incidents whose root cause analysis was completed between January 1 and December 8 this year, and the monthly average of investigated cases jumped from 96.8 in the first half to 192.2 in the second half.

Retention periods are more fragmented. Pickl keeps login and card information for up to 30 days from the last run, and keeps linked-account usage records for 365 days after a user leaves. SK Telecom's A. Ol keeps 180 days, KT's Leeum Cube keeps 12 months, and Kakao's TokTok Doctor up to one year, with training use open for up to five years. Every product carries its own number.

Enforcement force, however, is empty. The Personal Information Protection Commission will publish guidance on agentic AI personal data processing within the year and held a briefing on December 28, but the guidance only summarizes how existing law reads and provides no basis for sanctioning a violation. The reasoning behind the limits is written out in detail in model documentation. The work-level justification that would fill that gap does not exist as a document yet.

## Access Conditions Split by Country

The same logic has attached itself to infrastructure. According to Sangan Ilbo's diagnosis, the competitive axis in 2026 has moved past answering a question and generating a sentence, toward finishing work by using external tools and software on its own. OpenAI strengthened multi-step handling such as software development, browser navigation, and computer control with GPT-6 Astra in September. Anthropic cut execution cost 40% below the existing Opus 5 with Opus 5.5 in September. Google focused on holding context across long tasks with Gemini 4 Argon in October.

In Korea, Naver shut down Clova X, which it launched in August 2023, on April 9 this year and reorganized it as AI Tab. The membership beta passed 4 million cumulative users in two months, and in June it opened to all users.

At this point, picking one model does not finish the design. Defining in advance which model is allowed for which task is what counts as design. You have to confirm at the contract stage whether your data is used for the vendor's training and evaluation, whether a change in terms can cut access immediately, and what the replacement would be if it does. Model selection has moved from a technical choice to a supply chain compliance problem.

China has already put that cost into its calculations. An estimate was published that six major Chinese developers spend about 500 million dollars a year, roughly 670 billion won, securing training data from U.S. companies. Seongpa (Wavepub) sample analyzed 11,953 audio requests carrying the Claude identifier, presented evidence that about 99.2% came from automated collection bots at U.S. data centers, and announced restrictions on access to Claude and to AI agents.

## The Line Arrives as a Requirement

Restrictions that used to come from supplier autonomy are now turning into mandatory requirements. According to the Digital Daily AI security policy series, the government is pushing cloud migration of administrative and public institution information systems by 2030 while folding asset identification, security configuration checks, account and permission control, and log management into baseline requirements from 2027. It names the head of an institution as the final responsible party for information security and personal data protection, imposes management and oversight responsibility in the case of a major incident, and points toward raising the minimum penalty for an information leak to a pay cut.

Under the shared responsibility model, the provider manages infrastructure security such as servers and networks, while the institution manages accounts, permissions, and data. As outsourcing grows, institutional responsibility does not transfer to the provider.

In the United States, regulation is moving up to the compute itself. According to Etoday, President Trump declared on December 27 that he would not sign the bill strengthening semiconductor export controls on China, but he did not exercise a veto. After unanimous passage in the House on the 20th and the Senate on the 21st, the bill becomes law without a signature. It carries stronger congressional oversight, a duty for companies to track semiconductor distribution channels, and pressure on allies to adopt equipment export controls. Implementation could slip to the end of 2027 under the MATCH Act's 150-day allied agreement window and its waiver of up to 90 days on national security grounds.

The horizon reaches one step further. The same report, citing an analysis by Taepyeongyang Law Firm, reported that Congress is pushing legislation for a Remote Access Security Act that would regulate even service-model GPUs, where a user remotely borrows GPUs in a third country's data center. In that case the provider offering remote access itself becomes a regulated target. The unit of regulation has moved from equipment to service.

## Turning the Line into Code

December left one question. Can work keep going even as restrictions grow?

Looking for the answer in model selection misses it. The answer is in who wrote the line down, and in what format. ThakiCloud's agent-native cloud Paxis, now at v1.1 GA as a full product, manages this question with four first-class resources. Skills, Tools, Policies, and Audit Logs all become registration targets together.

Per-task model selection is CostRouter's job. It sets by rule which model goes with which task, and connects to a fallback path when a particular vendor's access is blocked or a particular request is refused. Assume the three weeks of December in advance and fallback stops being disaster-recovery equipment and becomes a standing requirement.

Permissions get written as code in Policies. Autonomy is divided into units from L0 to L3, and a policy gate holds that line. The line a model draws on its own product and the line an organization draws for its agents share the same grammar. But an organization's line only means something if it is checked at the point of execution rather than in a document.

Execution happens inside an isolated sandbox and every action lands in Audit Logs. That is because recording who took which action on which basis is exactly what an audit unit is. The reason shadow AI ranks as the third threat is not that detection technology is short, but that there is no record to ask what was approved. Integrations are managed by putting a standard format on MCP connectors and the skill market. That way the definitions of skills and tools stay as they are even when the model changes.

Finally, wherever the line is drawn, the same rule has to apply. Sovereign and on-prem K8s based (ai-platform) deployments become the channel through which finance and public sector customers, who need to block by contract their data from being used for a vendor's training and evaluation, meet the account and permission control and log management required from 2027 in the same format.

The suppliers drew the line first. What is left is not deciding whose document the line goes into, but building a structure where work does not stop when someone tries to cross it. That is exactly the homework the three weeks of December left.

## References

This post synthesizes the following news.

- Seoul Economic Daily, ["Claude Excluded"... Chinese AI Industry Puts a Lock on Anthropic](https://www.sedaily.com/article/20131414?ref=naver)
- Maeil Business Newspaper, [Can AI Crack Internet Encryption? Google Also Limits Gemini Math Research](https://www.mk.co.kr/article/12243830)
- Digital Daily, [[AI Assistant 3, End] An Assistant That Reads All My Mail and Messages... What About Permissions and Retention?](https://www.ddaily.co.kr/page/view/2026122611371486088)
- Sangan Ilbo, [[2026 Industry HOT6 1] AI in 2026, Beyond Conversation, Toward Execution](https://kidd.co.kr/news/248604)
- Etoday, [Trump Reverses Plan to Sign Chip Control Law, Accepts Implementation [Summary]](https://www.etoday.co.kr/news/view/2665572)
- Yonhap News, [Next Year's Five Cyber Threats: AI Autonomous Hacking Spreads, and Shadow AI Risk](https://www.yna.co.kr/view/AKR20261225051100017?input=1195m)
- Digital Daily, [[AI Security Policy Diagnosis 2] Institution Responsibility That Stays Even When Operations Are Outsourced... Public Cloud Security...](https://www.ddaily.co.kr/page/view/2026122523172948745)