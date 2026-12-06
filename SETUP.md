# SETUP (for AI agents)

You were sent this repo to install it as a skill and use it. Follow these steps exactly; stop and report any step that fails.

## 1. Check prerequisites

```bash
python3 --version   # >= 3.9
node --version      # >= 18
ffmpeg -version     # any recent
git --version
```

Install any that are missing with the system package manager (e.g. `sudo apt install -y python3 nodejs npm ffmpeg git`). Don't proceed without all four.

## 2. Install the skill

Pick the skills folder of the agent you are:

| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/claude-code-wrapped` |
| Other / unsure | any directory, e.g. `~/claude-code-wrapped` |

```bash
git clone https://github.com/JulianSchwabCommits/claude-code-wrapped <folder>
cd <folder>
npm install
npx playwright install chromium
```

If Chromium fails to launch on Linux/WSL: `npx playwright install-deps chromium`.

`SKILL.md` in the repo root is the skill definition (frontmatter `name` + `description`). Claude Code picks it up in a new session; other agents can read `SKILL.md` as instructions.

## 3. Run it

1. Ask the user for their IANA timezone (e.g. `Europe/Zurich`). Default `UTC`.
2. `CW_TZ=<timezone> ./run.sh`
3. Expect `claude-wrapped.html` and `claude-wrapped.mp4` in the repo folder and a line like `wrote work/stats.json | messages N | tokens N | est. cost $N`.

## 4. Verify before reporting

Follow "Before you hand it over" in `SKILL.md`: screenshot a few frames, check for overlaps and wrong numbers, and cross-check totals with `scripts/verify.mjs`.

## 5. Report

Give the user the two file paths, the headline numbers, and say the cost is an estimate (API-equivalent list prices). Don't upload the video or `work/stats.json` anywhere; they contain the user's project names.

## Notes

- Reads only `~/.claude/projects/*/*.jsonl`. Custom location: `CW_ROOT=<dir>`.
- Needs Claude Code history to exist; if `~/.claude/projects` is empty, tell the user there is nothing to show.
- Don't edit the counting rules in `scripts/analyze.py` (dedupe by message id + request id) unless the user asks.
