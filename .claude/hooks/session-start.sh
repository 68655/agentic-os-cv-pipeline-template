#!/bin/bash
# Load goals: print memory + where things are, as context for the session.
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" 2>/dev/null || exit 0
echo "## CV pipeline loaded"
cat memory/MEMORY.md 2>/dev/null
echo
echo "Profiles: $(ls -d playbooks/profile-* 2>/dev/null | xargs -n1 basename 2>/dev/null | tr "\n" " ")| jobs on file: $(ls playbooks/jobs 2>/dev/null | grep -vc _delivered)"
echo "Rules: .claude/CLAUDE.md  | Pipeline: .claude/skills/cv-pipeline/SKILL.md"
exit 0
