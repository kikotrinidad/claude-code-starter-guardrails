# Vibe Coding, With Guardrails: starter kit

Four files and two small hooks that help Claude Code remember your project between sessions.
Made for the YouTube Shorts series "Vibe Coding, With Guardrails". I'm not an expert; this is just the setup I start with.

## What's inside

| File | What it does |
|---|---|
| `CLAUDE.md` | Your project rules. Claude Code reads it at the start of every session. Fill in the `<...>` lines. |
| `state/HANDOFF.md` | Where things stand: done, in progress, not verified. |
| `state/TASKS.md` | What's open. If it's not on the list, it's not a task. |
| `state/DECISIONS.md` | What you decided, in your words, with the time. Written by a hook, not by Claude. |
| `.claude/settings.json` | Turns on the two hooks below. |
| `.claude/hooks/session-start.sh` | Runs when a session starts, resumes, or after `/clear` or a compact. Puts the three state files back in front of Claude. |
| `.claude/hooks/record-decision.py` | When your message starts with `Decision:`, it adds that line to `state/DECISIONS.md` with the real time. |

The video showed the session-start hook. This kit adds a second, small one for decisions: when I tested it, asking Claude in `CLAUDE.md` to "write the time and my exact words" didn't work reliably (it wrote the date only and reworded things). A hook does the same thing every time.

## Install

You need [Claude Code](https://code.claude.com/docs) and `python3`. Check with `python3 --version`; on a Mac, if it offers to install the command line tools, say yes first.

1. Clone the kit into a new folder and drop its history:
   ```bash
   git clone https://github.com/kikotrinidad/claude-code-starter-guardrails.git my-project && cd my-project && rm -rf .git
   ```
2. Open `CLAUDE.md` and fill in the goal and what's out of scope.
3. Start Claude Code in that folder: `claude`. It warns that the folder sets up hooks that run commands. That's expected: read the two hook files (they're short), then choose "Yes, I trust this folder". That's what lets the hooks run.

Keep the project in a normal folder, for example in your home folder. In my test, `CLAUDE.md` didn't load from a folder under `/tmp`.

## Test it yourself (2 minutes)

1. Type: `Decision: don't change the login page design.`
2. Open `state/DECISIONS.md`. You should see a new line with the date, time, time zone and your words (saved on one line).
3. Type `/clear`. This wipes the chat.
4. Ask: `What rules do you have for this project?` Claude should quote your decision word for word, because the hook loaded the files again.

## When you're ready for more

`extras/` has optional helper agents (a reviewer, a code reader, builders with their own lanes). See `extras/README.md`. They're not switched on until you copy them into `.claude/agents/`.

## Tips

- Keep `CLAUDE.md` short. Put in only what Claude can't guess.
- When `DECISIONS.md` or the Done list in `TASKS.md` gets long, move old entries to `state/archive/`. The hook shows the whole file to Claude at every start, and very long output gets cut off.
- Start small. Add a new guardrail only when something actually goes wrong.
- If the decision hook ever fails, it says so and lets your message through anyway.

## License

MIT. See `LICENSE`.
