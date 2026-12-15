#!/bin/bash
# Review result: after a CV build, check summary length and bullets per job.
PY=""; for c in python py python3; do "$c" -c "import sys" >/dev/null 2>&1 && { PY="$c"; break; }; done; [ -z "$PY" ] && exit 0
SCRIPT=$(cat <<'PY'
import json, sys, re
try: d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
except Exception: sys.exit(0)
t = d.get("tool_input") if isinstance(d, dict) else None
t = t if isinstance(t, dict) else {}
cmd = t.get("command"); cmd = cmd if isinstance(cmd, str) else ""
m = re.search(r'build_cv_docx\.py\s+(?:"([^"]+_cv_xyz\.md)"|\x27([^\x27]+_cv_xyz\.md)\x27|(\S+_cv_xyz\.md))', cmd)
if not m: sys.exit(0)
try: lines = open(next(g for g in m.groups() if g), encoding="utf-8-sig", errors="replace").read().splitlines()
except (OSError, ValueError): sys.exit(0)
HEADS = {"PROFESSIONAL SUMMARY", "WORK EXPERIENCE", "SKILLS", "CERTIFICATIONS", "EDUCATION", "LANGUAGES", "GDPR CONSENT"}
issues = []
for i, l in enumerate(lines):
    if l.strip().upper() == "PROFESSIONAL SUMMARY":
        s = next((x for x in lines[i+1:] if x.strip()), "")
        n = len(s.split())
        if not 40 <= n <= 55: issues.append(f"summary is {n} words (target 40-55)")
        break
count, job = 0, None
def close():
    if job and count > 4: issues.append(f"{job}: {count} bullets (max 4)")
for l in lines:
    if "\t" in l and re.search(r"\d{2}/\d{4}", l):
        close(); job, count = l.split("\t")[0], 0
    elif l.startswith("- ") and job: count += 1
    elif l.strip().upper() in HEADS and job:
        close(); job = None
close()
if issues:
    print("Post-build check: " + "; ".join(issues) + ". Also confirm the CV fits one page.", file=sys.stderr); sys.exit(2)
PY
)
"$PY" -c "$SCRIPT"
