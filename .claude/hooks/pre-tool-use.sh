#!/bin/bash
# Guardrail: block CV sources that break house rules before they are written.
PY=""; for c in python py python3; do "$c" -c "import sys" >/dev/null 2>&1 && { PY="$c"; break; }; done; [ -z "$PY" ] && exit 0; HOOK_INPUT="$(cat)" "$PY" - <<'PY'
import json, sys, re, os
try: d = json.loads(os.environ.get("HOOK_INPUT") or "{}")
except ValueError: sys.exit(0)
t = d.get("tool_input") if isinstance(d, dict) else None
t = t if isinstance(t, dict) else {}
path = t.get("file_path") or ""
if not path.endswith("_cv_xyz.md"): sys.exit(0)
text = t.get("content") or t.get("new_string") or ""
bad, section = [], None
if re.search(r"GDPR|I consent to the processing", text): bad.append("GDPR/consent clause (only if the user asked for one)")
for line in text.splitlines():
    s = line.strip()
    if s and s.isupper(): section = s; continue
    # Skills and Languages lines: "Group: a, b, c" - no brackets (no levels, no sub-lists)
    if section in ("SKILLS", "LANGUAGES") and ":" in s and ("(" in s or "[" in s):
        bad.append("brackets in Skills line: " + s[:80])
if bad:
    print("House-rule block: " + "; ".join(bad), file=sys.stderr); sys.exit(2)
PY
