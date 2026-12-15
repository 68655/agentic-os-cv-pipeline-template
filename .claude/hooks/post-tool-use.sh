#!/bin/bash
# Review result: after a CV build, check summary length and bullets per job.
PY=""; for c in python py python3; do "$c" -c "import sys" >/dev/null 2>&1 && { PY="$c"; break; }; done; [ -z "$PY" ] && exit 0; HOOK_INPUT="$(cat)" "$PY" - <<'PY'
import json, sys, re, os
try: d = json.loads(os.environ.get("HOOK_INPUT") or "{}")
except ValueError: sys.exit(0)
t = d.get("tool_input") if isinstance(d, dict) else None
t = t if isinstance(t, dict) else {}
cmd = t.get("command") or ""
m = re.search(r'build_cv_docx\.py\s+(?:"([^"]+_cv_xyz\.md)"|\'([^\']+_cv_xyz\.md)\'|(\S+_cv_xyz\.md))', cmd)
if not m: sys.exit(0)
try: lines = open(next(g for g in m.groups() if g), encoding="utf-8").read().splitlines()
except OSError: sys.exit(0)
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
    elif l.strip().isupper() and l.strip() and job:
        close(); job = None
close()
if issues:
    print("Post-build check: " + "; ".join(issues) + ". Also confirm the CV fits one page.", file=sys.stderr); sys.exit(2)
PY
