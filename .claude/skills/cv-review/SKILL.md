---
name: cv-review
description: Three-agent CV review against a job description — a senior recruiter (flaws and mistakes), an ATS system (missing criteria that would keep the CV out of the top 5 for a callback, no scores), and an improvement coach (specific places to improve). Use only when the user asks for a review (not a tailored CV), or types /cv-review.
---

# CV review: three agents

The user pastes a job description (JD) and a CV. Run three reviewers in parallel, then combine their findings.

## 1. Save the inputs
Write the JD to `<job>_jd.txt` and the CV exactly as pasted to `<job>_cv.txt` in the working directory, where `<job>` is a short slug for the company. The agents read these files.

If the user also asks for a rewrite, do it **before** the review and review the rewritten version, applying the house rules in section 4.

## 2. Spawn three agents in parallel (one message, three Agent calls, general-purpose)
Give every agent the absolute paths to both files and tell it not to edit files. **No scores** unless the user explicitly asks for them.

**Agent 1: Senior recruiter, flaws and mistakes.**
A senior recruiter with 10+ years in the JD's field and region. Skim the CV for 30 seconds, then read it properly. Report:
- red flags and credibility problems (inflated or unverifiable claims, numbers duplicated across jobs, tense mismatches, weak verbs like "supported" or "helped", gaps between jobs, job-hopping, title inconsistencies)
- mistakes (typos, inconsistent dates and formats, wrong certification names, unclear claims)
- the interview questions the CV would trigger

Keep it under 450 words.

**Agent 2: ATS system tuned to this JD (no score).**
Act as the applicant tracking system for this exact job. Do NOT score. Report:
- a two-column table, "Matched (in JD and CV)" | "Missing (in JD, not in CV)", covering every requirement, responsibility, skill, tool and nice-to-have in the JD
- **missing criteria that would keep this CV out of the top 5 candidates picked for a callback**, ranked most damaging first
- formatting issues that could break parsing (special bullet glyphs, words broken across lines, pipes or tables, multi-column layouts, inconsistent dates, missing location, nonstandard headings, missing contact fields)

Keep it under 450 words.

**Agent 3: Improvement coach.**
Read the JD and the CV, then list specific places to improve, in priority order. For each, give:
- the exact CV line or section
- what's wrong with it for this job
- a rewritten example line, using [placeholders] for any number or fact the user must supply

Also list what can't be fixed by rewording and needs real experience, a course or a certification. Keep it under 450 words.

## 3. Combine the reports in chat
- **Senior recruiter:** flaws and mistakes
- **ATS:** the matched vs. missing table and the missing criteria for a top-5 callback (no score)
- **Coach:** places to improve
- **Agreement:** where the agents agree, plus the top 3 actions

Then offer to apply the fixes.

## 4. House rules for any rewrite
Follow `.claude/CLAUDE.md`. Before rewriting, list the job ad's skills missing from the CV and ask the user which ones they really have; add only confirmed items.

Any rewrite follows CV-STRUCTURE.md (layout, summary formula, bullets per job, one page).
