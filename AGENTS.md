# AGENTS.md - instructions for any AI coding agent (Codex, Cursor, Gemini CLI, Copilot, Claude Code…)

This repo is a CV pipeline: it turns job ads into tailored one-page CVs and tracks callbacks. Nothing here applies to jobs or sends email.

Read in this order before doing anything:
- **First run / the user pasted their own CV:** follow Step 0 of the cv-pipeline skill (save it as a profile, confirm the facts, ask the exact current job title).
0. `CV-STRUCTURE.md` - the exact layout every CV must follow.
1. `memory/CONTEXT.md` - one-page project summary and every decision (latest wins).
2. `.claude/CLAUDE.md` - the CV house rules. They apply in every tool, not only Claude Code.
3. `.claude/skills/cv-pipeline/SKILL.md` - the step-by-step pipeline.
4. `.claude/agents/*.md` - one file per role (router, researcher, ats, recruiter, builder, cv-auditor). If your tool has no sub-agents, do the roles yourself in that order.

Data: `playbooks/<profile>/base_cv.txt` + `facts.md` (the ONLY facts a CV may use), `playbooks/jobs/<slug>/` (one folder per job).
Build a .docx: `python3 .claude/skills/cv-pipeline/build_cv_docx.py <cv_xyz.md> "<Company> Resume DD-MM.docx" 10` (needs `pip install python-docx`).

Checks that Claude Code runs automatically as hooks - do them by hand in other tools:
- no GDPR/consent line; no brackets in Skills lines
- summary 40-55 words; max 4 bullets per job (current and previous job 3-4, older jobs 2-3); one page; layout in CV-STRUCTURE.md; never apply for jobs or send email for the user
- after delivering a CV, log it in `tracker/cv_log.csv` and commit

Never invent facts, numbers or dates. Always ask the user before adding a skill that is not in facts.md.

Notes for non-Claude tools:
- `.claude/agents/*.md` start with Claude-specific frontmatter (model, tools, effort) - ignore it and follow the text.
- No tick-box tool? Use the terminal Y/N script: write the questions to `questions.json`, ask the user to run `python .claude/skills/cv-pipeline/ask_skills.py <path>/questions.json` (one question at a time, y or n required before the next), then read `answers.json`. No file-send tool? Give the file paths.
- One-page check on any OS: `python .claude/skills/cv-pipeline/check_one_page.py "<file>.docx"` (LibreOffice or Microsoft Word).
- Windows: use `python` (or `py`) where the docs say `python3`.
