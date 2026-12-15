#!/bin/bash
# Wrap up: remind to log delivered CVs and commit; never blocks.
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" 2>/dev/null || exit 0
if [ -n "$(git status --porcelain 2>/dev/null)" ]; then
  echo "Reminder: uncommitted changes. Log delivered CVs in tracker/cv_log.csv, then commit and push." >&2
fi
exit 0
