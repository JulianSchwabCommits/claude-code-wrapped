---
name: claude-code-wrapped
description: Builds a "Claude Code Wrapped" video (1920x1080 MP4 + self-contained HTML) from the user's local Claude Code history in ~/.claude/projects: messages, sessions, tokens, estimated API cost, activity per day and hour, top projects and tools, streaks and records. Use when the user asks for a Claude Code Wrapped, a usage recap, or a video/stats summary of their Claude Code usage.
---

# Claude Code Wrapped

Turns `~/.claude/projects/*/*.jsonl` into a ~60 s recap video. Everything runs locally; the only network calls are `npm install` and one download of LiteLLM's public price list.

## Run

From this skill's directory (the folder containing this file). No sudo is needed for any step; never ask the user to run sudo.

1. First time only: `./install.sh` (installs npm deps with a bundled ffmpeg, Chromium, and Chromium's system libs without root). Needs `python3` 3.9+ and `node` 18+.
2. `./run.sh` (timezone auto-detected; `./run.sh --no-render` for HTML only).
3. Outputs land in this folder: `claude-wrapped.html`, `claude-wrapped.mp4` (also kept under `out/<timestamp>/`, never overwritten).

## Before you hand it over

- Look at 5-6 frames (Playwright screenshot of the HTML with `#render`, calling `seek(t)` at t = 4, 10, 16, 22, 34, 53) and check for overlaps and wrong numbers.
- Cross-check totals: `node scripts/verify.mjs ~/.claude/projects` must match `work/stats.json` for messages, sessions and token fields (a few messages' difference is the live session still writing).
- Cost is an estimate (API-equivalent list prices); say so. Don't upload the outputs: they contain project names.

## Method (don't change without reason)

- Messages: `user`/`assistant` lines with a timestamp; user lines that only contain tool results are skipped.
- Tokens: sum input, output, cache read and cache creation from assistant `usage`, **deduped by (message.id, requestId)** keeping the final snapshot; without this, tokens are double-counted ~2x.
- Tools: every `tool_use` block, not deduped. MCP tools are grouped as "MCP <server>".
- Days are UTC dates, hours use `CW_TZ`, work block = gap between messages <= 30 min.

Env vars: `CW_TZ` (timezone override), `CW_ROOT` (projects dir), `CW_WORK` (scratch dir, default `work/`).
