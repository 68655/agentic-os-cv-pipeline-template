# 🤝 Contributing

Thanks for helping make job hunting less painful! Good contributions:
- 🤖 **Better screening:** sharper ATS or recruiter mechanics in `.claude/agents/` (cite sources in `.claude/agents/references/`).
- 🌍 **More ATS systems:** notes on how a system you know (Workday, SuccessFactors, Teamtailor, eRecruiter, Personio…) parses, filters and ranks.
- 🪝 **Hooks and checks:** new guardrails in `.claude/hooks/`, mirrored as manual rules in `AGENTS.md`.
- 🧩 **Other agents:** tested GitHub Actions setups for non-Claude agents in `automation/README.md`.
- 🐛 Bug fixes in `build_cv_docx.py` or `tracker/build_dashboard.py`.

Rules:
1. **Never commit real personal data.** Use the Jane Doe examples; no real names, emails, phones or application history.
2. Keep the core principle: **only confirmed facts, always ask before adding a skill.** PRs that make CVs invent experience won't be merged.
3. One topic per pull request, with a short note on what changed and why.
