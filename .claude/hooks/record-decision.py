#!/usr/bin/env python3
# UserPromptSubmit hook: if your message starts with "Decision:", append it to
# state/DECISIONS.md in your words with the real clock time and time zone.
# The hook writes the line, not Claude, so the wording and time can't drift.
# It never blocks your message: on any error it prints a short note and exits 0.
import datetime, json, os, sys


def main():
    data = json.load(sys.stdin)
    if not isinstance(data, dict):
        return
    prompt = (data.get("prompt") or "").strip()
    if not prompt.lower().startswith("decision:"):
        return
    words = " ".join(prompt.split(":", 1)[1].split())  # your words, saved on one line
    if not words:
        return
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or "."
    path = os.path.join(root, "state", "DECISIONS.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    stamp = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f'- {stamp} — "{words}"\n')
    print(f"Recorded in state/DECISIONS.md by the hook at {stamp}. Don't write it again.")


try:
    main()
except Exception as e:  # never block the prompt
    print(f"record-decision hook: could not save the decision ({e})", file=sys.stderr)
sys.exit(0)
