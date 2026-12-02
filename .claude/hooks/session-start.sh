#!/bin/sh
# SessionStart hook: runs when a session starts, resumes, or after /clear or a compact.
# Whatever it prints is put in front of Claude, so the state files come back every time.
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
echo "== Project memory (loaded by the SessionStart hook) =="
for f in state/HANDOFF.md state/TASKS.md state/DECISIONS.md; do
  [ -f "$f" ] && { echo "--- $f"; cat "$f"; }
done
exit 0
