# Claude Code Wrapped

A Spotify-Wrapped-style video of your own Claude Code usage, built from your local history. 60 s, 1920×1080, plus a self-contained HTML you can open in a browser.

**Scenes:** totals · estimated API cost per model · token anatomy · activity per day · time of day · top projects · top tools · records (streak, busiest day, longest work block) · outro.

## Install with an AI agent (easiest)

Send your agent this:

> Install and run https://github.com/JulianSchwabCommits/claude-code-wrapped, follow SETUP.md

No sudo, no questions: the agent installs it as a skill, builds your video and reports back.

## Install by hand

```bash
git clone https://github.com/JulianSchwabCommits/claude-code-wrapped ~/.claude/skills/claude-code-wrapped
cd ~/.claude/skills/claude-code-wrapped
./install.sh   # npm deps (bundled ffmpeg), Chromium, and its system libs, all without sudo
./run.sh       # timezone auto-detected
```

Needs `python3` 3.9+ and `node` 18+. Output: `claude-wrapped.html` and `claude-wrapped.mp4`. HTML only: `./run.sh --no-render`.
Play the HTML live in a browser, or append `#render` and call `seek(t)` for frame-exact control. Clone it into `~/.claude/skills/` and Claude Code also picks it up as a skill ("make my Claude Code Wrapped").

## How the numbers work

- Reads `~/.claude/projects/*/*.jsonl` only. Nothing is uploaded; the only download is [LiteLLM's public price list](https://github.com/BerriAI/litellm).
- Tokens are deduped by `(message.id, requestId)`; without that they double-count.
- Cost is **estimated, API equivalent**, not what you were billed.
- Days are UTC, hour-of-day uses the detected timezone (`CW_TZ` to override), a work block ends after a 30 min gap.

`scripts/verify.mjs` recomputes the totals independently so you can cross-check.

## Privacy

The generated video and `work/stats.json` contain your project names and usage. They're git-ignored; think before sharing them.
