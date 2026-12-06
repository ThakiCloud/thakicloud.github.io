---
title: "The CLAUDE.md the Agent Drafts Itself"
excerpt: "Claude Code Desktop can now have Claude read your project and draft the CLAUDE.md itself. You can edit CLAUDE.md, memory, and settings.json right in the app, and start a session without any folder at all. Organized against the official docs."
seo_title: "Claude Code Desktop: CLAUDE.md auto-draft and in-app config editing"
seo_description: "On December 4, 2026, Claude Code Desktop moved agent configuration into the app: Claude drafts your CLAUDE.md, and instructions, memory, and settings get an in-app surface. Folder-less sessions and a 35% faster Windows worktree creation, organized against the official docs."
date: 2026-12-06
last_modified_at: 2026-12-07
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "settings"
tags:
  - claude-code
  - desktop-app
  - claude-md
  - agentops
  - ai-coding
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/claude-code-desktop-claude-md-draft/"
---

Three scenes. You open a new project in Claude Code Desktop and get prompted to write a CLAUDE.md. You want to change one permission rule and end up hunting for a settings file in a separate editor. Or you have no project to start with, you just want to make one thing, and the app asks you to pick a folder first.

This post is for developers who run an AI coding agent daily and are deciding whether to update Claude Code Desktop. The conclusion up front: the core of the December 4 announcement is not one new feature. It is the agent's "configuration" — instructions, memory, environment settings — moving from files to a first-class surface in the app. And the agent now writes a draft of its own instructions.

Anthropic's official account @ClaudeDevs posted two tweets on December 4, 2026, each with a demo video of roughly 20 seconds. Here is what they say. Claude can now draft your CLAUDE.md, and you can edit CLAUDE.md, memory, and settings.json right in the app. Sessions without a folder preview the pages, images, and PDFs Claude makes. And worktrees are about 35% faster to create on Windows. This post walks through the announcement in the order of "what the official docs say, what the announcement claims, and what the limits are."

![Claude Code Desktop, December 4, 2026 update](/assets/images/claude-code-desktop-claude-md-draft-hero.webp)
*The glass panel on the wall: configuration moves from files in a drawer to a surface next to the conversation.*

## In plain terms

Think of it as an office's rulebook.

Before, the rulebook was a file in a drawer. To read it you opened a separate editor, and to change it you had to find the file yourself, edit it, and save it. The rulebook and the conversation always happened in different rooms. The new desk has a glass panel on the wall. The rulebook (CLAUDE.md), the HR records (auto memory), and the building's facility settings (settings.json) are pinned to that panel, and you can edit them with a pen, right there.

The eye-catching change is that the employee writes a draft of the rulebook themselves. When the panel is empty, the employee (Claude) reads the materials in the office (the files in the folder), writes a draft of the rules, and pins it to the wall. Writing is no longer a from-scratch task. It becomes a review of the draft.

There is also a meeting room with no materials. You bring no folder, you just sit down and talk, and whatever the employee makes (pages, images, PDFs) is pinned to the wall as a preview.

In this post, CLAUDE.md is the "rulebook", auto memory is the "HR records", settings.json is the "facility settings", and the app's session details panel is the "wall".

## What kind of desk is this app

If you come from the CLI, the structure of the Desktop app is worth mapping first. Against the official docs, it goes like this.

Inside the Claude Desktop app, Claude Code lives as the Code tab. The same app also has chat and Cowork, which handles Dispatch and longer agentic work. In the Code tab, each conversation is a session. A session has its own chat history and project folder, independent of any other session. You can run several in parallel, and that is the default usage.

Session isolation is a defining trait. When needed, a session creates its own git worktree and works inside it. Parallel sessions use their own copies of the same repository, so they do not step on each other's files. The screen is a drag-and-drop pane layout. Chat, diff, browser, terminal, and file editor panes can be arranged however you like, and side chats, computer use, and Dispatch (sending sessions from your phone) continue on the same screen.

Environments come in four flavors: cloud, local, SSH, and WSL. You pick one from the environment selector, and local environments can save their folders for reuse. The Environment card, the star of this post, is where the environment's details show up. When the Instructions and Memory items start appearing on that card for local sessions, the "environment the session works in" becomes a surface you can touch inside the app.

## The rulebook the agent writes

The first tweet opens with "Claude can now draft your CLAUDE.md for you." In the official docs, this is the **Draft for me** button.

Let me pin down where the two files sit. CLAUDE.md is the project instruction file Claude reads when working in that folder. It is loaded every session and acts as context. settings.json is the machine-level and user-level configuration file, covering permissions, model, hooks, and environment variables. The former is "what the agent should know". The latter is "how the machine runs". Until now, both were quietly sitting somewhere in a folder or a home directory, as files.

In a local session, if the session details panel's **Environment** card shows **Instructions** and **Memory**, you can view and edit the folder's CLAUDE.md and auto memory in the app. If the **Instructions** field is empty, clicking **Draft for me** has Claude suggest instructions based on the folder's files. The flow is "empty rulebook → Claude reads the folder → a draft is pinned to the wall".

![Two new inputs and outputs. An empty rulebook in, a Claude-drafted instruction set out (first card). A prompt with no folder in, artifact previews out (second card).](/assets/images/claude-code-desktop-claude-md-draft-fig-io-en.webp)
*The input and output of Draft for me: the folder's code files go in, and a draft of the project's instructions comes out. The second card is the folder-less session.*

What this changes is not the speed of writing, but the direction of writing. CLAUDE.md was originally a file humans wrote for the agent. You had to figure out what the project does, how it runs, and which rules to document, and write them yourself. Now the agent reads the code, drafts the instructions, and a human reviews. "The agent writes the rules it will follow" used to be a slogan. As a button, it became a default operation.

One condition to state explicitly. The announcement says "On paid plans, for local folders." The docs specify a Pro, Max, Ultra, Team, or Enterprise plan and Claude Desktop v18.19841.0 or later. The target is local folder sessions. Cloud and SSH sessions are not covered.

## Not a file, but a screen

The phrase "along with memory and settings.json" is a bigger change than it looks.

The docs are explicit that, in a local session, the folder's CLAUDE.md and auto memory can be viewed and edited in the app. The memory here is not the session history. It is the auto memory that Claude accumulates and manages on its own. The "working memory" that you previously had to open a file to see is now an editable object in the app. Deleting a stale memory, correcting a fact, recording a new preference, all of it now happens on the same screen as the conversation.

For settings.json, it helps to read the docs and the announcement side by side. The announcement says it is editable in the app. But in the docs' file pane, `.claude/settings.json` (and `.mcp.json`) is treated as read-only. To change it, you open it in another app (VS Code, Cursor, Zed, etc.). The app's settings screen (Settings > Code) manages part of the settings file. For example, the default permission mode for new local sessions (permissions.defaultMode) is set there. So, precisely: the editing surface for instructions and memory is inside the app, while settings.json is read-only in the file pane and is managed in-app through the settings screen. Whether it is a raw file editor or a screen that writes settings, the direction is the same. From a structure where you have to "go find" the file, to a structure where you "edit" it on a surface.

![Before, you hunted for the config file in another editor. Now the session's Environment card opens instructions and memory, and an empty rulebook gets a Claude-drafted first pass.](/assets/images/claude-code-desktop-claude-md-draft-fig-arch-en.webp)
*Two ways to fix config files: the drawer file edited in a separate editor, versus the Environment card where instructions and memory are opened in the session.*

```mermaid
flowchart TB
    A[Local session starts<br/>pick a folder] --> B[Session details panel<br/>Environment card]
    B --> C[Instructions<br/>CLAUDE.md]
    B --> D[Memory<br/>auto memory]
    C --> E{Is the rulebook empty?}
    E -->|yes| F[Draft for me<br/>Claude reads the folder's files and drafts]
    E -->|no| G[Open existing CLAUDE.md]
    F --> H[Review · edit with a pen<br/>in the app]
    G --> H
    H --> I[Session behavior<br/>applies the edited rules]
    D --> I
```

*The flow of the new config surface. In the local session's Environment card you open Instructions and Memory, and if the rulebook is empty, Draft for me gives you a Claude draft to edit in the app.*

## The meeting room with no materials

The second tweet opens with "You don't need a folder or repo to get started."

Sessions without a folder now preview the pages, images, and PDFs Claude makes, and cloud sessions can start without a repo.

Until now, the entrance to Claude Code Desktop was a folder. You picked a project, a session opened, and "start without materials" was not a first-class state. If you wanted to make one page or one image, you had to prepare a folder first. Now even the empty state has a function: whatever is made in a conversation without a folder is pinned to the wall as a preview. The built-in Browser pane already had app preview capability. This change extends "preview" from apps to the artifacts themselves (pages, images, PDFs).

"Cloud sessions without a repo" deserves separate attention. The starting point of a cloud session used to be a repository. Now it can be none. Opening a cloud session with just a prompt is possible. What that means is that "where the work happens" and "the conversation" are no longer bound together. You no longer need to prepare a workspace in advance for small jobs like a one-page report or a single figure. The conversation becomes the entrance. Note, though: the docs say the file pane for cloud, SSH, and WSL sessions remains read-only. Edits are made by asking Claude. "No repo" is about the starting point, not about the editing surface.

## 35% on Windows

The announcement's last line is short: "worktrees are about 35% faster to create on Windows."

A worktree is a copy of the workspace that a session uses on its own. The Desktop app's parallel session model gives each session its own workspace (git worktree isolation), so how fast you can enter a new session depends directly on how fast the workspace is copied. 35% is a number Anthropic stated itself, not an independent measurement. For someone running several parallel sessions on Windows, the reduction in "wait time until the first prompt" is tangible. The announcement gives no figures for macOS or Linux.

![The only number in the announcement. Windows worktree creation speedup.](/assets/images/claude-code-desktop-claude-md-draft-fig-bars-en.webp)
*The only number in the announcement: Windows worktree creation 35% faster, a first-party claim by Anthropic.*

## What this means for us

Read through the Paxis lens. Paxis is ThakiCloud's Agent-Native Cloud, and it treats Skills, Tools, Policies, and Audit Logs as first-class resources. Skills an agent will use are selected by BM25 in the Skill Harness and run in an isolated sandbox, and every action passes through a policy gate and an audit log. This change is a move in the same direction: lifting the resources an agent needs to operate (instructions, memory, settings) from files to a surface. If skills are first-class resources, Anthropic just showed with a button that instructions and memory are first-class resources too.

First, the cost of the configuration loop goes down. Before, changing an agent's behavior meant going to find the rules file, opening it, and editing it. Once that becomes the same window and the same screen, the distance between "witnessing a mistake" and "fixing the rule" shrinks. The speed of agent operations (AgentOps) is set by that interval. The reason Paxis keeps policy changes and audit logs on one screen is, at the end of the day, the same interval problem.

Second, the config surface becomes an object of governance. When a file becomes a screen, there are people who see it, people who edit it, and a record. The fact that the wall itself is now inside the product means the wall needs an owner. In enterprise environments, who can see or edit the rulebook in the session window becomes a policy issue. The docs' enterprise settings (managed settings) and permission mode controls are already an extension in this direction.

## The scope and what is still unconfirmed

First, the settings.json gap. The announcement says "editable in the app", while the docs' file pane is read-only. The structure we can confirm today is a combination of settings-screen management and a read-only file. A raw settings.json editor inside the app is not yet confirmed in the docs. It is worth remembering that the announcement and the docs may be pointing at different surfaces.

Second, the scope is narrow. Paid plans, local folders. Free plans and cloud or SSH sessions cannot use the CLAUDE.md draft or in-app editing. In environments where cloud sessions are the mainstream, the core of this update, the "wall", is not visible.

Third, 35% is a first-party claim. There is no independent benchmark. For someone on Windows running parallel sessions, it is a number to verify yourself.

Fourth, "many small improvements" is a teaser. The only feature named in the tweet text is the CLAUDE.md draft. The rest is a 20-second video. Even combined with the folder-less sessions and worktree speed from the second tweet, the full list of "many improvements" is not in the text. This post covers only the confirmed scope.

## In closing

On December 4, Claude Code Desktop moved three things. The agent writes a draft of its own rulebook. The rulebook and working memory can be edited on the app's wall with a pen. And a session can start in a meeting room with no materials.

What developers who use Claude Code daily should take away is one sentence. After updating the app, in a new project, do not write CLAUDE.md yourself. Press Draft for me and review the draft the agent wrote. The quality of that draft is the answer to "how well does the agent read a codebase".

The office wall is now part of the product. And the rulebook is written, from the very start, by the person who will follow its rules.

## References

The feature descriptions follow the official documentation and the official announcement account, checked on December 7, 2026.

- Claude Code docs, [Claude Code on desktop](https://code.claude.com/docs/en/desktop): the Draft for me button, the Environment card with Instructions and Memory, the plan and version requirements (Pro, Max, Ultra, Team, Enterprise, Claude Desktop v18.19841.0 or later), and the file pane's read-only behavior
- Claude Code docs, [Overview](https://code.claude.com/docs/en/overview): the desktop app among the execution surfaces
- Anthropic's official developer account, [@ClaudeDevs](https://x.com/ClaudeDevs): the December 4 announcement account, source of the CLAUDE.md draft, folder-less sessions, and the roughly 35% Windows worktree creation speedup
