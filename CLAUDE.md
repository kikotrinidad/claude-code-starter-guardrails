# Project rules

- Goal: <one line: what this project is>
- Out of scope: <things Claude should not touch>
- Never: print secrets, push, or delete data without asking.
- Start of session: read state/HANDOFF.md, state/TASKS.md and state/DECISIONS.md (a hook also loads them for you).
- Decisions: when I start a message with `Decision:`, a hook writes it to state/DECISIONS.md in my exact words with the time. Don't edit that file yourself; follow what's in it.
- Keep state/HANDOFF.md current: update it after each step.
- Done = shown working by a command that ran. Never say "should work". Anything not checked goes under "Not verified" in state/HANDOFF.md.
