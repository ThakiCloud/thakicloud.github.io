---
title: "What to cut from a CLAUDE.md draft in Claude Code Desktop"
excerpt: "A generated project guide can preserve local paths and obsolete commands. Try the remaining instructions from a fresh checkout."
seo_title: "What to cut from a CLAUDE.md draft in Claude Code Desktop | ThakiCloud"
seo_description: "A generated project guide can preserve local paths and obsolete commands. Try the remaining instructions from a fresh checkout."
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
lang: en
---

A generated guide tells every developer to run a script under one person’s home directory. It worked on the machine where the guide was written. It will fail on the next checkout.

## Decide what belongs to the team

A December 4 demonstration of Claude Code Desktop showed the app reading a project to draft `CLAUDE.md` and editing project instructions, memory and `settings.json` in place.

![Drafting project instructions in the desktop app](/tech-blog/assets/images/claude-code-desktop-claude-md-draft-fig-io-en.webp)

Remove personal paths, temporary workarounds and commands that refer to scripts the repository no longer ships. Keep the working directory, setup command and test invocation a teammate can actually reproduce. Local preferences can stay in personal settings.

![Project guidance and local settings in separate views](/tech-blog/assets/images/claude-code-desktop-claude-md-draft-fig-arch-en.webp)

## Start a session with no prior context

Ask for a small change in a fresh checkout. Watch which test command the agent chooses and whether it can find the result. If it needs an explanation from yesterday’s conversation, add that missing project detail. If it copies a machine-specific assumption, cut the line that supplied it.

## Sources and further reading

- [Claude Code on desktop](https://code.claude.com/docs/en/desktop)
- [Overview](https://code.claude.com/docs/en/overview)
- [@ClaudeDevs](https://x.com/ClaudeDevs)
