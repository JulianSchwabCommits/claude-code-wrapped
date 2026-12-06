# Claude Code Wrapped

A Spotify-Wrapped-style video of your own Claude Code usage, built from your local history. 60 s, 1920×1080, plus a self-contained HTML you can open in a browser.

**Scenes:** totals · estimated API cost per model · token anatomy · activity per day · time of day · top projects · top tools · records (streak, busiest day, longest work block) · outro.

## Quick start

```bash
git clone https://github.com/JulianSchwabCommits/claude-code-wrapped
cd claude-code-wrapped
npm install && npx playwright install chromium
CW_TZ=Europe/Zurich ./run.sh        # your IANA timezone; default UTC
```

Needs `python3`, `node` 18+ and `ffmpeg`. Output: `claude-wrapped.html` and `claude-wrapped.mp4`.
HTML only: `./run.sh --no-render`. Play live in a browser, or append `#render` and call `seek(t)` for frame-exact control.

## Use it as a Claude Code skill

Clone it into your skills folder and ask Claude for "my Claude Code Wrapped":

```bash
git clone https://github.com/JulianSchwabCommits/claude-code-wrapped ~/.claude/skills/claude-code-wrapped
```

AI agents: see [SETUP.md](SETUP.md).

## How the numbers work

- Reads `~/.claude/projects/*/*.jsonl` only. Nothing is uploaded; the only download is [LiteLLM's public price list](https://github.com/BerriAI/litellm).
- Tokens are deduped by `(message.id, requestId)`; without that they double-count.
- Cost is **estimated, API equivalent**, not what you were billed.
- Days are UTC, hour-of-day uses `CW_TZ`, a work block ends after a 30 min gap.

`scripts/verify.mjs` recomputes the totals independently so you can cross-check.

## Privacy

The generated video and `work/stats.json` contain your project names and usage. They're git-ignored; think before sharing them.
