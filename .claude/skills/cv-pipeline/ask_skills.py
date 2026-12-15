"""Terminal Y/N skill questions - for Windows, Linux, Codex, Gemini CLI or any tool without tick-boxes.
One question at a time; you cannot move on until you answer y or n.

Usage:  python ask_skills.py questions.json   ->  writes answers.json next to it
questions.json: ["Have you done SQL? Can it go in your current job?", "Have you used Jira?", ...]
answers.json:   {"Have you done SQL? ...": true, "Have you used Jira?": false, ...}
"""
import json, os, sys

def ask(q, i, total):
    while True:
        try: a = input(f"\n[{i}/{total}] {q}\n  (y/n) > ").strip().lower()
        except EOFError: sys.exit("\nStopped - no answers saved.")
        if a in ("y", "yes"): return True
        if a in ("n", "no"): return False
        print("  Please type y or n.")

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    src = sys.argv[1]
    qs = json.load(open(src, encoding="utf-8-sig"))
    answers = {q: ask(q, i, len(qs)) for i, q in enumerate(qs, 1)}
    out = os.path.join(os.path.dirname(os.path.abspath(src)), "answers.json")
    json.dump(answers, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    yes = [q for q, v in answers.items() if v]
    print(f"\nSaved {out}: {len(yes)} yes, {len(answers) - len(yes)} no. Go back to your AI tool and say 'done'.")
