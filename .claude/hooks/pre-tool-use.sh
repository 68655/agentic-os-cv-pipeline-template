#!/bin/bash
# Guardrail: block CV sources that break house rules before they are written.
PY=""; for c in python py python3; do "$c" -c "import sys" >/dev/null 2>&1 && { PY="$c"; break; }; done; [ -z "$PY" ] && exit 0
SCRIPT=$(cat <<'PY'
import json, sys, re
try: d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
except Exception: sys.exit(0)
t = d.get("tool_input") if isinstance(d, dict) else None
t = t if isinstance(t, dict) else {}
s = lambda v: v if isinstance(v, str) else ""
path = s(t.get("file_path"))
if not path.endswith("_cv_xyz.md"): sys.exit(0)
text = s(t.get("content")) or s(t.get("new_string"))
HEADS = {"PROFESSIONAL SUMMARY", "WORK EXPERIENCE", "SKILLS", "CERTIFICATIONS", "EDUCATION", "LANGUAGES", "GDPR CONSENT"}
bad, section = [], None
if re.search(r"I consent to the processing|^\s*GDPR CONSENT\s*$", text, re.M | re.I):
    bad.append("GDPR/consent clause (only if the user asked for one)")
for line in text.splitlines():
    st = line.strip()
    if st.upper() in HEADS: section = st.upper(); continue
    # Skills lines look like "Group: a, b, c" - no brackets. In an Edit snippet with no heading, check any such line.
    if section in ("SKILLS", "LANGUAGES", None) and re.match(r"^[A-Za-z][\w &/+-]{0,40}:\s", st) and re.search(r"[(\[]", st) and not st.startswith("- "):
        if section or "new_string" in t: bad.append("brackets in Skills line: " + st[:80])
if bad:
    print("House-rule block: " + "; ".join(bad), file=sys.stderr); sys.exit(2)
PY
)
"$PY" -c "$SCRIPT"
