#!/bin/bash
# Guardrail: never push to a PUBLIC repo (your CV lives in playbooks/). Private repos are fine.
INPUT="$(cat)"
case "$INPUT" in *git*push*) ;; *) exit 0 ;; esac
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
url="$(git remote get-url origin 2>/dev/null)"
slug="$(printf '%s' "$url" | sed -E 's#(\.git)?$##; s#^.*github\.com[:/]##')"
code="$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "https://api.github.com/repos/$slug" 2>/dev/null)"
if [ "$code" = "404" ]; then exit 0; fi   # not visible without login = private
if [ "$code" = "200" ]; then
  echo "Push blocked: $slug is PUBLIC and would publish your CV. Make the repo private (Settings > General > Danger Zone > Change visibility), then push." >&2; exit 2
fi
echo "Push blocked: could not confirm that $slug is private (no network or not GitHub). Check it, then push yourself." >&2; exit 2
