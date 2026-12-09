---
title: "45-Second Single Takes, 70 References: Alibaba's HappyWan Arrived Closed"
excerpt: "Alibaba's fourth-generation video model HappyWan (Wan 4.0) made its first appearance on fal on December 7. A 45-second single take, 70 reference inputs, native audio. No weights, no technical report, no official Alibaba announcement. Where the axis of competition in video generation has moved, and what that buries into the platforms that serve it."
seo_title: "HappyWan (Wan 4.0) debuts on fal: 45-second single takes, 70 references, closed API"
seo_description: "Alibaba's fourth-generation video model HappyWan was announced on fal on December 7, 2026. 45-second single takes, up to 70 reference inputs, native audio. The shift to a closed API and what it means for inference platforms."
date: 2026-12-09
last_modified_at: 2026-12-09
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - happywan
  - wan
  - video-generation
  - alibaba
  - fal
  - ai-video
  - text-to-video
  - gpu-scheduling
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/en/news/happywan-wan4-fal-launch/"
---

If you decide which model to wire into a customer-facing video generation service (advertising, short dramas, product films), or if you have to build the GPU scheduling to accommodate that model, this is the post for you. The conclusion first. Alibaba's fourth-generation video model, HappyWan (Wan 4.0), has moved the axis of competition in video generation. From "can it be made" to "how long can it be made consistently, and how many references can be pinned at once." And it arrived not as open weights anyone can download, but as a closed API.

![A film held in a single take, with references accumulating around it](/assets/images/happywan-wan4-fal-launch-hero.webp)
*HappyWan's first appearance. A 45-second single take, 70 references, native audio. fal announced it first on December 7; Alibaba is still silent.*

## A 45-Second Film You Don't Have to Stitch

The core of the announcement is one number. HappyWan produces up to 45 seconds of video in a single generation. Its predecessor, Wan 3.0 (August 2026), had a 30-second ceiling. In video generation, "how much can one pass produce" is not just a spec. Short clips have to be stitched together, and the stitch points are exactly where character identity, lighting, and story fall apart. Until now, the quality of AI video was decided less by how well each clip was made and more by how well the clips were stitched.

fal's announcement says this differently. A "full commercial, or a short-drama episode" comes out of "one generation," and there is no "stitching" process. In practice, 45 seconds means fitting a typical 30-second-or-so commercial into a single generation. The model works through five endpoints: text to video, image to video, reference to video, edit video, and extend video. The last two stand out. Edit does not mean "make it again." It changes specific time segments and visual elements inside an already-produced clip. Extend lengthens the end. It is a structure closer to a video editing pipeline than to a generation API.

There is one internal contradiction in the resolution spec. The official notice says "every endpoint outputs up to 720p," while a fal spokesperson separately mentioned "1080p video with synced audio." The model page as of now presents 720p as the output ceiling. 1080p remains the spokesperson's remark. Recording both is correct, and when building a business on top of numbers, 720p is the value to treat as confirmed.

```mermaid
flowchart TB
    A[Inputs: text / image / video] --> B{HappyWan five endpoints}
    B --> C[Text to video]
    B --> D[Image to video]
    B --> E[Reference to video]
    B --> F[Edit video]
    B --> G[Extend video]
    C --> H[Up to 45s single take]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[Native audio: dialogue + music + SFX]
    I --> J["Output: 720p (1080p is the spokesperson remark)"]
```
*HappyWan's five endpoints and the output path. A 45-second single take, native audio, 720p output.*

## 70 References: 50 Images, 10 Videos, 10 Audio Clips

The second number is 70. HappyWan accepts up to 70 reference inputs per generation: 50 images, 10 videos, 10 audio clips. In video generation, references play the role of pinning down "who, looking like what, in which place, sounding how." Character sheets, location references, previous clips, voice samples. The number of references you can pin at once is the ceiling of the consistency you can demand from the model. With 70, you can put an entire short-drama "cast" into one generation, not just the protagonist's face. The moment there is a reference-to-video endpoint, whether "this person, this place, this object" holds across a whole clip becomes the model's ability test.

This number is also a requirements list for the caller. 70 is merely "the maximum the model can accept." The references actually needed for one piece of content vary with the script and character design. In practice you must version these inputs and record which reference set was attached to which generation, or you cannot reproduce the same result. The moment references become data, input staging becomes an engineering problem as heavy as model selection.

Audio is native. It is not a post-hoc overlay. Dialogue, music, and sound effects come out in the same pass as the video. On-screen text supports more than 30 languages and dialects. The community's "AI acting" conversation started here. PJaccetturo, who announced the launch on X, wrote "AI acting is 99% solved now" and that "everyone we showed this film to teared up." That is one user's subjective impression, not a benchmark number. Still, the fact that the axis of the review became "acting (emotional performance)" shows how far the discussion of video models has come.

![References in, a single take out](/assets/images/happywan-wan4-fal-launch-fig-io-en.webp)
*What goes in and what comes out. 70 references (50 images + 10 videos + 10 audio) plus a prompt go in, and a 45-second single take with native audio comes out.*

## fal Announced First, and Alibaba Is Still Silent

The launch order is more interesting than the specs. The announcement was issued on December 7, 2026 by fal, the inference API platform, with a San Francisco dateline, and the source reads "SOURCE fal." As of now, there is no separate official announcement from Alibaba, and reports say the official repository holds only a README. HappyWan is, for now, a model you can "use," not a model you can "own."

Access is a single fal API key. Python and JavaScript clients are provided, and it is available from fal Agent, the fal MCP server, and the browser playground. Billing is pay-per-use, with no minimums and no subscription. The price sheet is per-second, by resolution: $0.05 at 480p, $0.10 at 720p, $0.20 at 1080p. A single 45-second 1080p video costs $9.00 at list price, and $4.50 during the discount window. A fal spokesperson described the model as "one of the best state of the art models that we've launched" and also as "known for producing 1080p video with synced audio." That is where the 1080p remark comes from.

The promotion structure is dense. 50% off for the first 7 days. Signed-in users get 2 free 480p generations via fal Agent or MCP. Plans started or upgraded by December 14 receive free 720p credits (usable until January 31).

| Plan | Price | Free 720p credits |
|---|---|---|
| Starter | $20 | 5 |
| Standard | $50 | 15 |
| Pro | $200 | 100 |
| Max | $1,000 | 250 |

![Free credits per plan](/assets/images/happywan-wan4-fal-launch-fig-bars-en.webp)
*Free 720p generations bundled with plans. For plans started or upgraded by December 14, usable until January 31.*

## The Wan Lineage, From Open to Closed

To read this move, look at the Wan lineage. Wan 2.1 shipped in 2025 with open weights. The technical report (arXiv 2503.20314) describes a family of diffusion-transformer-based video generation models, with weights published in two sizes, 1.3B and 14B. It bundled several tasks into one framework: image-to-video, instruction-guided editing, and personal video generation. Inference code came along on GitHub, and the all-in-one creation/editing model VACE later released weights as well.

The name "Wan" meant "an open video model you can self-host." Wan 3.0 (August 2026, 30 seconds) continued that lineage, but the fourth-generation HappyWan is a closed API. A clear strategic pivot. The open side holds the 2.1 lineage; the closed side holds the newest generation.

![The open-weight era vs. the API era](/assets/images/happywan-wan4-fal-launch-fig-arch-en.webp)
*Execution path comparison between Wan 2.1/2.2 (open weights) and HappyWan (proprietary API). The path of downloading weights from Hugging Face and serving on your own cluster becomes fal.ai's five endpoints with per-second billing.*

The interpretation is not singular. One side reads it this way: 45-second single takes, native audio, and 70-reference control have grown the compute and data requirements into a regime where opening the weights costs more than the API revenue. The other side reads it this way: the "newest-generation experience" is the API's job, and the "self-hosting experience" is the open lineage's job, a two-track operation. For companies that built video pipelines on Wan 2.1, the question is not "should we use HappyWan?" It is "how do we manage the open rung and the closed rung inside the same architecture?"

## What Video Models Cost the Platform

This is where the perspective of the people running inference platforms shifts. For whoever wires HappyWan into their own service, or serves video models on their own GPUs, a 45-second single take is first and foremost a scheduling problem. A text generation request uses the GPU for a few hundred milliseconds. A 45-second video generation uses it for several minutes. Add the memory for producing native audio in the same pass as video, plus 70 reference inputs, and one request becomes a long, large, heavy job. In a K8s + Kueue environment, the quota unit, preemption policy, and wait-queue accounting need to be redesigned around "generation time" rather than "request count."

ThakiCloud's Metis serves inference workloads of many shapes on K8s. Video generation is one of the most extreme shapes among them. Long, heavy requests like HappyWan are the point that tests a platform's scheduling and cost accounting. Conversely, this is also the workload where "just call the API" is most dangerous. The per-request cost is high, and cost accumulates as the sum of "generation time," not as a "call count." Reference jobs add the duration of input reference video to the bill at the same tier (still images and audio are free). A 45-second source clip plus a 45-second output at the same tier means 90 billed seconds, or $18 at 1080p list. The more references you use, the more the strength of "control" translates into the burden of "cost."

Paxis is the agent perspective. HappyWan hangs up MCP. That means an agent can call it as a tool. In a video production workflow (script, shot list, generation, edit, extend), model selection and generation control become agent actions. What is needed then is a per-generation audit log of "which prompt, which references, which model version, at what cost." Paxis is designed to treat Skills, Tools, Policies, and Audit Logs as first-class resources, and it corresponds one-to-one with this demand.

## What This Launch Hasn't Answered Yet

The limits are clear. First, there are no third-party benchmarks. Every number came from fal's announcement, and quality (character consistency, motion, audio sync) has no independent verification yet. The community's "99% solved" is a marketing sentence, not a measured value. Second, the resolution contradiction. The official text says 720p, the spokesperson remark says 1080p. Until the two solidify into one, you cannot talk about the output quality of the service built on top. Third, the closedness. Without weights there is no fine-tuning, no self-hosting, no on-prem. The data called references and prompts leaves for fal's infrastructure. For customers who cannot send content data out of the country, this is a disqualifier, not a spec issue.

Fourth, 45 seconds is still short. It is enough for one short-drama episode or one commercial, and not enough as a unit of film or series. 70 references are a strength in the shape of "control," and on the caller side an engineering burden of "prepare and stage 70 inputs." Fifth, pricing is still moving. The first-7-days 50% discount ends December 14 at 00:00 UTC, and what price it settles into afterward is not yet known. That the cost of one 45-second generation (up to $9 at 1080p list, $18 with reference video) accumulates on a different scale from text generation will decide the production call.

## To Close

Take three points. First, the axis of competition in video generation is now length, consistency, and reference count. Second, Alibaba's fourth generation arrived closed, and the Wan lineage has become an open/closed two-track structure. Third, the unit for platforms serving video models is no longer "request count" but "generation time and per-request weight." If you have a customer-facing video workflow, running it once during the 7-day 50%-off window is worth the cost. But do not wire the production pipeline directly to a closed video API. An abstraction layer that can swap the model, and a ledger that tracks per-generation cost, are the conditions for not being stranded when the next Wan arrives.

## References

This post synthesizes the following sources.

- Original source: [X post announcing HappyWan's fal launch](https://x.com/hjguyhan/status/2130259281534656875)
- fal, [HappyWan model page (announcement, 2026-12-07)](https://fal.ai/models/fal-ai/happy-wan)
- ToolsDig via DEV Community, [Alibaba's HappyWan generates 45 seconds of video with native dialogue and sound, now live on fal](https://dev.to/paullovelace/alibabas-happywan-generates-45-seconds-of-video-with-native-dialogue-and-sound-now-live-on-fal-53g)
- Wan 2.1 technical report, [Wan: Open and Advanced Large-Scale Video Generative Models (arXiv:2503.20314)](https://arxiv.org/abs/2503.20314)

All numbers are based on fal's December 7 announcement, with third-party verification still pending. 1080p is a fal spokesperson remark; the official text says 720p.
