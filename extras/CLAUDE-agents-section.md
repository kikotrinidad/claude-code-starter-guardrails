<!-- Paste everything below this line at the end of your CLAUDE.md when you start using the agents in extras/agents/. -->

## How builders work
- Builders are the backend, frontend, database and devops agents. Each one owns its lane (see the agent file) and touches nothing outside it.
- Builders never commit, push, start or install anything, or edit the state files. The main session does that, and only when I say so.
- Docs have one owner: docs-writer. Builders list "Docs needed" in their report instead of editing docs.
- A builder stops and reports when a step is outside its brief.

## Stop conditions
Stop, report and wait for me when a step:
- is outside the brief;
- would install, start, push, commit or delete anything;
- touches a secret or a live/production system;
- contradicts what the docs or DECISIONS.md say.

## HANDOFF.md owner
Once the handoff-writer agent is installed, only it rewrites state/HANDOFF.md, at close-out. The main session stops editing that file directly.

## Common report
Every agent ends with:
- **Changed:** files and what changed.
- **Checked:** each command it ran and the result, or "not run".
- **Docs needed:** what the docs-writer should update.
- **Not done:** each item, with who should pick it up.
- **You must run:** commands only I should run.

## Close-out (end of a session)
1. Update state/TASKS.md (move finished items to Done).
2. Ask the handoff-writer agent to rewrite state/HANDOFF.md.
3. Tell me what is uncommitted and ask before committing.
