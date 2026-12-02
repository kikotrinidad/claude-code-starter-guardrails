# Extras: agents (optional, for later)

Start with the main kit. When you're ready for more, these helper agents give Claude Code separate "lanes": one reviews, one reads code, one keeps the handoff current, and builders each own one part of the app.

They came from a bigger project of mine and were rewritten to be generic. You'll need to adjust them to your project.

## Install

1. The agents use git. If you removed `.git` when you installed the kit, run `git init` first.
2. Copy the agents you want into your project: `mkdir -p .claude/agents && cp extras/agents/review.md extras/agents/code-reader.md .claude/agents/`
3. Paste `CLAUDE-agents-section.md` at the end of your `CLAUDE.md`.
4. Replace the placeholders in the files you copied: `<app dir>`, `<frontend dir>`, `<schema dir>`, `<deploy dir>`, `<app URL>`.
5. Restart Claude Code and type `/agents` to see them.

## The agents

| Agent | Lane | Edits files? |
|---|---|---|
| `review` | Checks a change for bugs and broken rules | No |
| `code-reader` | Answers "where is X / what calls Y" | No |
| `browser-qa` | Tests your web app in Chrome (needs Claude in Chrome) | No |
| `handoff-writer` | Rewrites `state/HANDOFF.md` at the end of a session | Only that file (old copies go to `state/archive/`) |
| `docs-writer` | Keeps the docs in step with the code | Docs only |
| `backend` | Server code | Its lane only |
| `frontend` | Web UI | Its lane only |
| `database` | Schema files (never applies them) | Its lane only |
| `devops` | Deploy files (never starts anything) | Its lane only |

The builder agents (backend, frontend, database, devops) assume a web app with a server, a SQL database and deployment files. Skip the ones you don't need, and edit their rules to fit your stack.

**Careful with `browser-qa`:** it works inside your real Chrome, where you're signed in, and it can run JavaScript in the page. Point it only at a local or test copy of your app, ideally in a separate Chrome profile with a test account, never at production or your real accounts. Read the file before you install it.

Good first pair: `review` and `code-reader`. Both are read-only.

The agent files set `model: sonnet`. Change it if you use a different model.
