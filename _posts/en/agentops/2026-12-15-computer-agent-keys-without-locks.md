---
title: "The Morning We Handed Over the Keys to Our Computers, Before Any Locks Existed"
lang: en
excerpt: "OpenAI's Skydive, Google's free Gemini agent, DeepSeek at the top of OSWorld. Three companies stretched out the same morning a hand that operates your computer for you. The lock to bind that hand is still an empty field."
seo_title: "The Morning Three Companies Showed Up With Free Agents | Computer Keys and Locks"
seo_description: "A read on today's AI news, tying together OpenAI Skydive, the Google Gemini agent, and DeepSeek V4.1-Flash. The agent battleground has moved to our own computers, and the enterprise risk has shifted from model performance to governance."
date: 2026-12-15
last_modified_at: 2026-12-15
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-frontier
  - llmops
  - paxis
  - thakicloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/computer-agent-keys-without-locks/"
---

This morning, three companies stretched out the same hand on the same day: a hand that operates a computer for you. The agent battleground has moved from the chat window to our own machines. OpenAI put out Skydive, which you steer by voice alone. Google began rolling out a free Gemini agent that runs multi-step work behind Gmail, Calendar, Docs, and Sheets. DeepSeek reached the top of a computer-use benchmark with a model that has about 16 billion active parameters.

Put the three stories side by side and one thing is common. All three companies made the agent work on top of your computer. The era of getting answers in chat is ending, replaced by an era that opens files, moves windows, and presses buttons. The problem starts here. As the number of hands grows, the question of who builds the locks that bind them remains.

This morning is special in one more way. Voice, free, and small models: three hands arrived at once. Had they come one by one, each could have been quietly absorbed into the existing narrative. But all three arriving together reads as a signal that the unit of agent competition is shifting from "how well it answers" to "how much of your computer you can entrust to it."

## What the Three Companies Handed Over Is All the Same Hand

Skydive's point is less about the "hand" and more about "voice." It runs on GPT-6.1, and the company introduces it as up to 26x faster. You do not move the mouse; the moment you speak, the cursor and windows move. Spoken commands like "open it, find it, move it" become cursor movement and window manipulation directly. Watching the screen and clicking happen at the speed of your voice, too.

Google's Gemini agent wears a different face. You pay nothing, and it takes on multi-step background work that shuttles between Gmail, Calendar, Docs, and Sheets. Work at the level of finding an email, drafting a reply, checking the schedule, and tidying a spreadsheet starts getting handled outside the chat window. It gets more delicate because it is free. What is free is the key; the emails and schedules behind the door it opens remain yours.

DeepSeek is the quietest but the sharpest row in this list. V4.1-Flash-1214, with about 16 billion active parameters, recorded 83.3% on the OSWorld computer-use benchmark. On the same benchmark, OpenAI's GPT-6.2 Sol scored 75.5%. It has not yet caught up with Anthropic's models. Still, it is clear this was a morning when a small model beat a larger one's score at "using a computer." OSWorld is a benchmark that scores whether an agent manipulates the screen directly to complete real tasks. It is not an exam where you write down an answer; the score is the finished work, so it is read differently. What changed is not the benchmark score but the weight it took to earn that score. With 16 billion active parameters, you attach fewer servers and burn fewer tokens, so you can run the same tasks more often. Computer use is no longer the exclusive province of flagship models.

## The Place Where the Sentence "Too Dangerous to Release" Disappeared

In the meantime, Anthropic's CEO Dario Amodei left one sentence in a CBS "60 Minutes" interview. He said they have never held a model that is dangerous or unpredictable enough to withhold from release. The venue matters. 60 Minutes is CBS's interview program, a place where a CEO speaks before a mass audience. Saying there "is no dangerous model" there is close to a public declaration, not a quiet technical judgment.

It has been a while since you could easily find a sentence like "we cannot release it because it is dangerous" in frontier model coverage. But when that sentence comes out on a morning like today, when agents have started typing directly on your keyboard, the weight is different. The danger here is a question of what the model can do, not what it knows.

It can be read as a signal that releasing the model is fine. It can also be read as a signal that once the released model starts working on top of your computer, the work is no longer the model company's problem; it has become yours. The two sentences point in the same direction on the same morning. The center of gravity of risk is moving from "how dangerous the model is" to "who lets the model be used, and under what scope."

## The Keys Have Arrived, but the Locks Have Not

The one signal to pin down here is "free." Google opened the Gemini agent up for free, and OpenAI put out a consumer Mac agent. For a consumer, the cost of receiving the keys is zero. The problem is the locks.

The moment an agent sends a reply from your Gmail, who approved it, what it read, and why it pressed that button are left to your memory. An individual can get by on "I just trust it." A company may be different. The same multi-step background work, when it stands on top of company email, company calendars, and company documents, needs a scope of approval, a record of execution, and someone to tend the failures.

Concretely, the locks look like this. A policy that says "this agent can read email but not send it." A record of who touched what and when. An isolated space that stops the task the moment strange behavior is caught. At home, habit plays that role. At work, habit cannot.

Speed adds a variable to this calculation. The reason Skydive leads with a number like "up to 26x" is that the faster it gets, the more total buttons the agent presses on your computer. When buttons are pressed more often and tasks run more frequently, there is that much more to record. The precision of the lock has to rise at the same speed as the agent.

## The Second Lock That No One Is Talking About Together

This digest contains two larger locks besides the agent locks.

The first is chips. Researcher Will DePue made clear that the forensic estimate of 27,000 to 40,000 Nvidia Blackwell GPUs physically located in mainland China is only a strict lower bound. It is a signal that far more controlled chips have piled up than people think. Chips have stopped being a performance question and become a question of borders and permission.

The second is data. Meta is reported to have planned an industrial-scale operation to buy and scan up to 20 million paper books, with the stated purpose of training AI models without paying licensing fees to authors. The copyright of training data has become another lock.

Chips decide where the agent can be placed, and data decides what the agent can learn. Both are questions of the agent's "location" and "materials."

The question chips and data leave behind has the same shape. It is "who uses it, where, under what permission." If the agent lock is the question a company asks within itself, the chip and data locks are questions that run across national borders and whole industries. It is a morning when three locks are being formed at once.

## Money Piles Up the Steel, Agents Just Lay Hands on It

Everything else in the news is a money story. Nscale received a financial guarantee from Nvidia to close a loan and intends to resume construction of a $45 billion Anthropic data center. Cloudflare agreed to supply over $8.6 billion in computing infrastructure to an unnamed top US AI company over seven years. OpenAI proposed building data centers on Wilks family land in Eastland County, Texas, at a minimum of $4 billion per facility and a minimum of $8 billion in total. The Arizona Attorney General is asking to block approval of SpaceX's $50 billion Colossus 3 supercomputing campus plan after a 24/7 construction approval has already been granted.

Lay the four stories side by side and there is one picture. Money piles up the steel, and agents just lay hands on top of it. While the steel is piling up, the discipline of the hands that work on top of it remains an empty field.

What stands out is the difference in contract length. Cloudflare's deal is seven years. Steel is piled up in seven-year contracts, while hands compete on a speed story like "up to 26x." Where the two timeframes collide, the side that always has to adjust is the hands.

## This Week, We Should Watch Who Installs the Three Locks

The news so far hands this week the following questions.

First, if the estimate of Blackwell chips in China was a strict lower bound, when and how will that number be verified. Once the lower bound is confirmed, the actual scale of the controlled chips is recalculated to be much larger than the current estimate. That is the moment the size of the chip lock changes.

Second, whether Meta's paper book scanning plan will actually be carried out, or whether it will get caught by copyright lawsuits. It is the test that decides whether the data lock becomes fixed as industry practice or falls back into a question of permission.

One more, on the side. Whether the Arizona Attorney General's request to block SpaceX's Colossus 3 will be accepted. If local regulation throws a brake on a giant campus, the location and speed of piling up the steel itself become a negotiating item again. The more authority is distributed to local regions, the more the question of where to run things moves to the front seat of corporate decision-making.

The last is the closest. The core is whether the free Gemini agent and Skydive set "a hand that uses the computer for you" as a standard. Once the standard hardens, the difference moves from models to governance. The axis of competition becomes who provides approval scope, execution records, and policy gates with more precision.

If that happens, the next contest is held not in a model announcement event but inside contracts and audit logs.

## There Is Already a Place Where Locks Are Sold

At this point, we can pull out ThakiCloud's Paxis. Paxis is ThakiCloud's Agent-Native Cloud, at the official product stage (v1.1 GA). You just have to translate the pain this news left directly.

Agent execution is work that runs in an isolated sandbox. Approval scope and autonomy level (L0 to L3) is work that is bound with a policy gate. Who did what is work that an audit log remembers. On a morning when small models run many times because they are cheap, choosing which model to use for which task becomes a problem of per-task model selection, like CostRouter. The more it runs, the more precise the lock must be. That is also why the L0 to L3 autonomy scale exists. As autonomy rises, the agent makes the judgment and the policy gate and audit log perform the check.

The locks on chips and data point to a wider terrain. MCP connectors and a skill marketplace, plus support for sovereign and on-premises K8s (ai-platform), are pieces that bring execution and governance inside your own environment without being tied to external supply. They take the shape of filling the empty space the news left this morning.

The keys have already arrived. The chip lock, the data lock, and the agent lock are all being formed at the same time. The place to install the locks is being prepared a little with each line of news.

## References

This post was written by synthesizing the news below.

- HuggingNews, [OpenAI Launches Skydive Voice-Controlled Mac Agent With Speeds Up to 26x Faster](https://huggingnews.com/ai/openai-launches-skydive-voice-controlled-mac-agent-with-speeds-up-to-26x-4f009fc7)
- HuggingNews, [Researcher Says Estimate of 27,000 to 40,000 Nvidia Blackwell Chips in China Is a Strict Underestimate](https://huggingnews.com/ai/researcher-says-estimate-of-27000-to-40000-nvidia-blackwell-chips-in-chi-a2ec4f47)
- HuggingNews, [Nscale in Talks With Nvidia for Financial Guarantee on $45B Anthropic Data Center](https://huggingnews.com/ai/nscale-in-talks-with-nvidia-for-financial-guarantee-on-45b-anthropic-dat-794d40f4)
- HuggingNews, [DeepSeek's V4.1 Flash Beats OpenAI's GPT-6.2 Sol on Computer Use With 16B Active Parameters](https://huggingnews.com/ai/deepseeks-v41-flash-beats-openais-gpt-62-sol-on-computer-use-with-16b-ac-029b6826)
- HuggingNews, [Anthropic CEO Says No AI Models Too Dangerous to Release](https://huggingnews.com/ai/anthropic-ceo-says-no-ai-models-too-dangerous-to-release-1dc2d347)
- HuggingNews, [Cloudflare Signs $8.6B AI Infrastructure Deal With Unnamed US Company](https://huggingnews.com/ai/cloudflare-signs-86b-ai-infrastructure-deal-with-unnamed-us-company-d3b1dfcc)
- HuggingNews, [Google Launches Free Gemini AI Agent to Automate Background Tasks](https://huggingnews.com/ai/google-launches-free-gemini-ai-agent-to-automate-background-tasks-99a50388)
- HuggingNews, [Meta Planned to Buy and Scan 20 Million Physical Books to Train AI Without Paying Authors](https://huggingnews.com/ai/meta-planned-to-buy-and-scan-20-million-physical-books-to-train-ai-witho-7752e575)
- HuggingNews, [Arizona AG Seeks to Block $50B SpaceX AI Center After 24/7 Build Approval](https://huggingnews.com/ai/update-arizona-ag-seeks-to-block-50b-spacex-ai-center-after-247-build-ap-fb7d5e08)
- HuggingNews, [OpenAI Plans at Least $8B for Texas Data Centers on Wilks Family Land](https://huggingnews.com/ai/openai-plans-at-least-8b-for-texas-data-centers-on-wilks-family-land-1c6f5d60)
