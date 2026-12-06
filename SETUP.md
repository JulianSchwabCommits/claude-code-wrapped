# SETUP (for AI agents)

You were sent this repo link and told to install it. Do exactly this. **Nothing here needs sudo.**

## Rules

- **Never ask the user to run `sudo` or `!` commands.** Agent shells and the `!` prompt have no terminal for a password, so it will fail. Everything below works without root.
- Don't ask for the timezone; `run.sh` detects it. Don't copy `~/.claude/projects` anywhere.
- The only network use is `npm`/Playwright downloads and one public price list (LiteLLM). Nothing is uploaded.

## 1. Install

```bash
git clone https://github.com/JulianSchwabCommits/claude-code-wrapped ~/.claude/skills/claude-code-wrapped
cd ~/.claude/skills/claude-code-wrapped
./install.sh
```

`install.sh` runs `npm install` (which also bundles a static ffmpeg), downloads Playwright's Chromium, and, if Chromium's system libraries are missing, unpacks them into `~/.cache/claude-code-wrapped/libs` without sudo.

Only `python3` (3.9+), `node` (18+) and `npm` must already exist. If one is missing, install it without sudo (e.g. `nvm`) or tell the user which one is missing. Don't proceed without them.

## 2. Run (when the user asks for their Wrapped)

```bash
./run.sh              # video + HTML
./run.sh --no-render  # HTML only
```

Output: `claude-wrapped.mp4` and `claude-wrapped.html` in the repo folder. The first line it prints is the detected timezone.

## 3. Verify, then report

1. Screenshot a few frames (see `SKILL.md`) and look for overlaps and wrong numbers.
2. Cross-check totals: `node scripts/verify.mjs ~/.claude/projects` and compare with `work/stats.json` (messages, sessions, tokens). A difference of a few messages is just the live session still writing.
3. Tell the user: the two file paths, the headline numbers, and that cost is an estimate (API-equivalent list prices). Don't upload the video or `work/stats.json`; they contain project names.

## If something fails

| Symptom | Fix (no sudo) |
|---|---|
| `ffmpeg: command not found` | Already handled: the bundled `ffmpeg-static` is used automatically. |
| Chromium `error while loading shared libraries` | `bash scripts/setup-libs.sh`, then re-run. `run.sh` also does this automatically. |
| `apt-get download` 404s (stale index) | Already handled: `setup-libs.sh` refreshes the index in a user-owned folder and retries. |
| `~/.claude/projects` empty | Nothing to show; tell the user. |
