---
title: "Freehand: the less the harness decides, the higher the frontier model scores"
seo_title: "Freehand: a hyper-minimal agent harness that beats vendor harnesses in all 11 settings, Microsoft paper"
seo_description: "Microsoft AgentOpt's Freehand gives the model only a shell, its own memory, and a meter, and leaves everything else to the model's decisions. With a ~200-word prompt, a single bash tool, transcript-file self-memory, and a per-turn cost meter, the harness scores higher than Codex, Claude Code, and Gemini CLI across all 11 settings in 5 domains, at 49% lower cost. Prompt strategies, fixed timeouts, and threshold compaction help weaker models but become a cage for frontier ones. With lower-tier models the vendor harnesses win back 5.1 to 6.7 points, so the right harness thickness moves with model capability."
excerpt: "A 3,000-word system prompt, fixed timeouts, threshold compaction. The decisions mainstream harnesses make on the model's behalf help weaker models but become a cage for frontier ones. Microsoft's Freehand gives only a shell, the model's own memory, and a meter. Top score in all 11 settings, 49% lower cost, and the fastest time."
date: 2026-12-07
tags:
  - freehand
  - agent-harness
  - minimal-harness
  - bitter-lesson
  - microsoft-agentopt
  - context-self-management
  - per-turn-metering
  - cost-optimization
  - terminal-bench
  - osworld
canonical_url: "https://thakicloud.com/tech-blog/en/research/freehand-minimal-agent-harness/"
categories: [research]
author_profile: true
toc: true
---

![Freehand: a key and a gauge in the dark, abstract hero](/assets/images/freehand-minimal-agent-harness-hero.webp)

A post for developers who run frontier models inside agent loops, or who build platforms on top of those loops. Microsoft AgentOpt's paper Freehand, published on December 1st, reports that giving the model only a shell, its own memory, and a meter scores higher than the vendor harness in all 11 settings while cutting cost by 49%. This post covers the harness's design, three representative cases, and the lessons left for Paxis and ai-platform.

An agent harness has already made many decisions before the model sees the task. The system prompt prescribes the approach, and the tool suite and timeouts fix the mode of action. Threshold compaction decides what to remember. What the paper shows is that those decisions shift from assets to liabilities as the model gets stronger.

![Freehand title card: 11/11 top-score settings, 49% cost cut](/assets/images/freehand-minimal-agent-harness-fig-title-en.webp)

## In plain terms

Imagine handing a recipe card to the head chef of your favorite restaurant. A card that specifies everything from temperature and time to which knife and which pan to use. For an apprentice cook, that card is a safety device. For an experienced chef, the same card gets in the way. What the chef truly needs is only the kitchen, the ingredients, and a stopwatch.

The Freehand paper is the agent version of that analogy. A 3,000-word system prompt and fixed timeouts are a crutch for weaker models. For frontier models, the same devices become a cage. In the paper's own words, the presets are a crutch for weaker models and a cage for frontier ones. Freehand gives the model only the shell, its own memory, and the meter, and leaves everything else to the model's decisions.

## The one rule of the harness: shell, memory, meter

The Freehand design is done in four lines.

First, the prompt is only about 200 words. It carries just the mechanical description of the runtime environment; task strategy, behavioral constraints, and runtime nudges are all absent. That is the contrast with the Codex prompt that runs past 3,000 words.

Second, there is a single tool: bash. Given a shell instead of dozens of preset tools, the model builds its own scripts and tools per task. Command timeouts are set by the model, not the harness.

Third, the memory belongs to the model. The conversation transcript exists as an editable file, and the model trims its own stale output. There is no forced compaction at a threshold.

Fourth, the meter is exposed every turn. Context size, token count, elapsed time, and money spent are all visible on it. The model watches its own spend and adjusts the next action.

```mermaid
flowchart TB
    A["Task + ~200-word runtime description<br/>no strategy or constraints"] --> B["Model plans on its own<br/>tool choice, order, timeouts all model's"]
    B --> C["Single bash tool call<br/>model sets the timeout itself"]
    C --> D["Transcript file<br/>model reads and trims it itself"]
    D --> E["Meter<br/>context size, tokens, time, cost"]
    E --> B
```

The structural difference between a mainstream harness and Freehand, on one slide:

![Mainstream vendor harness vs Freehand: three fixed presets vs one rule](/assets/images/freehand-minimal-agent-harness-fig-arch-en.webp)

What Freehand returns looks the same across the three representative tasks. The input is only the task plus the ~200-word runtime description; the output is the completed trajectory's call count, time, cost, and result.

![Freehand input and output: three representative task results](/assets/images/freehand-minimal-agent-harness-fig-io-en.webp)

## The case where a 3,000-word prompt made the model refuse the task

The zdock task in Agents' Last Exam is a structural engineering simulation. Codex's 3,000-word-plus prompt was missing the biosecurity clause the task needed, and the model refused the task 10 out of 10 times. Given the same task with Freehand's ~200-word prompt, it passed 10 out of 10 in 5 model calls.

What the case shows is that as prompts get longer, rules, not the task, claim the model's attention first. Vendor system prompts pack safety, brand tone, and tool-usage guidance into one block. When one line of task-specific constraint disappears inside that block, the result is not a point difference in one of 11 settings; it is the difference between 0 and 1.

OSWorld 2.1 task 065 shows the same picture. With GPT-6-astra, Codex made 430 tool calls over 76 minutes, burned 50.7M tokens and $57.45, and failed. Freehand passed with 139 calls, 21 minutes, 2.86M tokens, and $9.95. Same model, same task. The difference is how many things the harness decided on the model's behalf.

## 100 PDFs to disk, context held under 73K tokens

The sec_10k_financial_parsing task parses a 78-page PDF. OpenCode read the PDF in chunks into context: 138K tokens were added at the 3rd call, reaching 260K tokens at the 44th. Total input 9.09M tokens, $13.09, score 0.914.

Freehand converted 100 PDFs to text files on disk first, and held context under 73K tokens across 27 calls. Total 1.16M tokens, $2.66, score 0.915. The score is on par; the cost is one fifth.

The key point is that the agent of memory management changes. A threshold-compaction harness edits context at moments the model does not know about. In Freehand, the transcript file is the model's working memory, and the model decides what to trim and when. Big resources like documents go to disk instead of context, and are read only when needed.

The payoff of self-set timeouts is clearest in Terminal-Bench 4's ctr-optimization task. mini-swe-agent applied a 30-second limit per command, and the price was 334 polling steps, 403 calls, 60.32M tokens, and $70.77. Freehand set one 24-minute wait call on its own and finished the same task with 42 calls, 0.72M tokens, and $2.28.

## 11/11 top score, 49% cost cut

The scope covers 5 domains, 3 frontier model families, and 11 settings. Freehand scored highest in all 11 settings and spent least in all 11 settings.

Against the vendor harnesses (Codex, Claude Code, Gemini CLI) the average is +5.1 points at −49% cost. The per-setting lead ranges from 2.5 to 7.6 points. It was also fastest on average. In a controlled side-by-side rerun of the same tasks, the other harnesses took 17 to 62 percent longer. Freehand also leads OpenCode, Pi, DeepSeek Harness, and a bash-only harness with fixed workflow and timeouts.

Each vendor's harness should be read on the premise that it is the harness that best fits its own model. GPT-6-astra pairs with Codex, Claude Opus 5.5 with Claude Code, Gemini 4 Carbon with Gemini CLI. Beating the paired opponent by 5.1 points on average points to a difference not in harness thickness but in who decides.

![Total cost per representative task: Freehand in single dollars while vendor harnesses spend tens](/assets/images/freehand-minimal-agent-harness-fig-bars-en.webp)

## The Bitter Lesson has come to the harness

The paper's title cites Rich Sutton's Bitter Lesson: knowledge we build into AI systems helps at first, and is eventually outgrown by general methods. The paper's claim is that this lesson has now reached the agent harness layer.

Presets that carry human decisions, the prompt strategy, the tool suite, the timeouts, the compaction threshold, are all fixed before the model sees the task. If the model is weak, that fixation is a safety device. If the model is strong, it becomes a ceiling. The paper's closing line: "As models grow stronger, the best harness is the one that decides the least."

One beat deeper: the thickness of the harness is a function of model capability, not a constant. The same Freehand flips the result on weaker models. With lower-tier models the vendor harness leads by 5.1 to 6.7 points, and the first-party harness wins again. So the precise statement is not "give less," but "take away nothing the model can decide itself."

## For Paxis, the lesson is to put the meter in front of the model

Paxis is ThakiCloud's Agent-Native Cloud, treating skills, tools, policies, and audit logs as first-class resources. The Skill Harness selects skills with BM25, the sandbox isolates execution, and the policy gate passes actions. Three lessons from the Freehand results apply to Paxis.

First, harness thickness should differ by model tier. That is a bifurcated design: a ~200-word runtime description and a single shell for frontier models, a structured prompt and preset tools for weaker ones. If the current Paxis loop uses the same presets for every model, measuring per model whether those presets are an asset or a liability is a direct derivative experiment from this paper.

Second, there is room to move the agent of context compaction to the model. The current mode, where the harness force-compacts at a threshold, edits working memory at moments the model does not know about. Letting the model edit the transcript file, and allowing a strategy that pushes to a file instead of compressing, is a memory-layer design question.

Third, the meter should be promoted to a resource the model sees. Paxis's cost visibility is currently a dashboard metric for operators. In the Freehand ctr-optimization case, the model switched to a wait call on its own once it could see its own polling cost, and tokens dropped to one eightieth. When context size, elapsed time, and cost are exposed in the prompt every turn, the operational metric becomes a model behavior variable.

Serving economics change from the ai-platform perspective too. 334 polls are 334 requests. When the model sets a 24-minute wait call on its own, both the request frequency and the token throughput hitting the serving layer fall. That is where the headroom to run more agent sessions on the same GPU comes from.

## Three boundaries before the conclusion

First, the result is conditional on frontier models. With lower-tier models the vendor harness leads by 5.1 to 6.7 points, and Freehand's "decide less" gets in the way in that range. Every model swap costs a re-tuning of harness thickness.

Second, it is a vendor self-reported benchmark. Microsoft compared its own harness against each vendor's first-party harness. Winning the paired opponent is strong, but independent replication is still needed. Since the code and prompts are published under the MIT license at github.com/microsoft/FreeHand, the replication barrier is low.

Third, the 5 domains are coding, OS operation, and agent tasks. Enterprise settings have policy layers that are genuinely needed while not stealing the model's attention. The zdock case shows the risk of policy bloat, but there are also cases where a reasonable constraint helps the model understand the task. The boundary is not "add no policy," but "check that policy takes attention only as much as the task needs."

## To close

Freehand is the paper that empirically demonstrates the Bitter Lesson at the harness layer. Giving the model the shell, its own memory, and the meter, and leaving the rest to the model's decisions, is that one rule. That rule produced the top score, the lowest cost, and the fastest time across all 11 settings.

Two first experiments are possible this week. Change the fixed polling in your running agent loop to a timeout the model sets itself, and convert document resources to text on disk instead of loading them into context. Then attach one meter where the model can see context size, token count, and cost every turn.

The code and prompts are published under the MIT license at [github.com/microsoft/FreeHand](https://github.com/microsoft/FreeHand). Install it from PyPI's freehand-ai; terminal, web, and desktop (beta) interfaces ship with it.

> 📄 **Full deep review (DOCX)**: [Download the detailed peer review on Google Drive](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view).

## Sources

- [Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442)](https://arxiv.org/abs/2612.02442)
- [FreeHand project page (Microsoft)](https://microsoft.github.io/FreeHand/)
- [microsoft/FreeHand (GitHub, MIT)](https://github.com/microsoft/FreeHand)
- [MLQ.ai: Microsoft's minimalist Freehand harness beats Claude Code and Codex at 49% lower cost](https://mlq.ai/news/microsofts-minimalist-freehand-harness-beats-claude-code-and-codex-at-49-lower-cost/)

> 📄 **Full deep review (DOCX)**: [Download the detailed peer review on Google Drive](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view).
