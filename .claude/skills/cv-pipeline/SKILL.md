---
name: cv-pipeline
description: Batch CV pipeline that works like a real job application, for several jobs at once (usually 3–5). Picks the best-fitting CV profile per job, runs a parallel swarm of ATS and recruiter agents, asks the user tick-box questions about every missing skill, then a writer → cv-auditor loop that aims for an 85-90% match (up to 3 rounds, escalating to Opus), and delivers "<Company> Resume DD-MM.docx" files. Use when the user pastes one or more job descriptions, or types /cv-pipeline.
---

# CV pipeline: a job application, N jobs in parallel

The pipeline mirrors a real application: the **ATS** ranks the CV against the job description, a **recruiter** reads it like a human, a **writer** tailors it, and the **auditor** verifies it. The user stays involved in only three places: the CV pick for in-between roles, the skill tick-boxes (always), and the final review.

**Swarm rule:** within one job the steps run in order. Across jobs the same step runs in parallel: one message with N Agent calls. Set the model and effort explicitly on every agent. Agents never ask the user anything; only the main session asks, at the steps marked **USER**.

No gate: every job is rewritten.

## 0. Setup and CV pick
- **First run / user pasted their own CV (USER):** if the user pastes or attaches a CV, or `playbooks/profile-*/base_cv.txt` still holds the Jane Doe example, set up a profile first:
  - save the CV as plain text in the CV-STRUCTURE.md order: PROFESSIONAL SUMMARY, WORK EXPERIENCE, SKILLS (languages as a Skills line), CERTIFICATIONS, EDUCATION ("Title<TAB>MM/YYYY - MM/YYYY", company on the next line, "-" bullets) to `playbooks/profile-a/base_cv.txt` (or a new `profile-<name>/` if they have several CVs), replacing the example
  - extract every fact it states into that profile's `facts.md` and show the user the list to confirm (tick-boxes); never add anything they did not write or confirm
  - ask their exact current job title and any personal rules, and note them in `memory/CONTEXT.md` and the "Your personal rules" section of `.claude/CLAUDE.md`
  - if the user has only one CV, delete the unused example profile folder (e.g. `playbooks/profile-b/`) so it is never picked
  - fill `memory/CONTEXT.md` and `playbooks/<profile>/README.md` (which roles this CV is for), replacing every `<placeholder>`
  - delete the example rows in `tracker/callbacks.csv` and `tracker/cv_log.csv` (keep the header line)
  - check `python -c "import docx"` works; if not, tell the user: `pip install -r requirements.txt` (macOS: in a venv)
  - then continue with the job ad(s) below
- Give each job a slug, e.g. `a_<company>`.
- Write `playbooks/jobs/<slug>/<slug>_jd.txt`.
- **Pick the CV yourself** from the profiles in `playbooks/` (each `profile-*/README.md` says which roles it fits). Read the JD and choose the closer one. Start from that profile's `base_cv.txt`.
- **In-between roles (USER, folded into the step 2 tick-box call so there's no extra wait).**
  - Ask one tab per in-between job: "Which CV for <Company>?", with one option per profile plus "Other CV (paste it)".
  - If the user skips or doesn't answer that tab, the auditor picks the stronger base and states why.
  - AskUserQuestion has no timer, so "no answer" means the user skipped it.
- Write `<slug>_cv.txt` from the chosen base. Build `<slug>_facts.md` from it, plus all confirmed facts in earlier facts files for that profile; cross-job facts carry over.
- Rewrites may use ONLY facts from the facts file plus facts the user confirms.

## Step 1: Screening swarm (2 agents per job, all jobs in parallel)

**ATS agent (Sonnet, high effort).** Acts as the applicant tracking system for this exact job and ranks how close the CV is to the JD. Returns:
- a matched vs. missing keyword table
- the major vs. minor missing skills
- knockout risks: language, degree, location, years, licence
- an **ATS match %**

**Recruiter agent (Sonnet, high effort; runs after its own job's ATS agent).** Reads the JD, the CV and the ATS report like a human recruiter. Returns:
- strengths, flaws and red flags
- the major skills missing
- a **recruiter match %**
- a one-line verdict

No gate: jobs under about 60% get a "weak fit" note but continue.

## Step 2: USER tick-boxes (always, before any rewrite; never skip this step)
- Ask about EVERY major and minor missing skill from screening, including core domain ones (ERP data, testing, accounting, programming…). Never assume a gap can't be filled.
- **Claude Code:** use AskUserQuestion tick-boxes, multiSelect.
- **Other tools (Codex, Gemini CLI…) or a plain terminal, incl. Windows:** write the questions as a JSON list to `playbooks/jobs/<slug>/questions.json`, ask the user to run `python .claude/skills/cv-pipeline/ask_skills.py playbooks/jobs/<slug>/questions.json` in their terminal (one Y/N question at a time; it won't move on until they type y or n), wait until they say done, then read `answers.json` next to it. Only `true` answers count.
- Either way:
  - one tab per job or skill group, up to 4 tabs per call; use a second call if there are more
  - each tab asks: "Have you done this? Can it go in your current job?"
  - name each skill concretely
  - say that unticked items stay off, and that anything not tied to a job goes to Skills only
- Put the CV-pick tabs for in-between roles in the same call.
- If the job for a ticked skill is unclear, ask a short follow-up.
- Add only confirmed items to `<slug>_facts.md` and note which other jobs they apply to.

## Step 3: Writer ↔ auditor loop (target 85-90%, 85% sweet spot, up to 3 rounds)

**Target: 85-90% match (85% is the sweet spot), not 100%.** The CV should speak the company's language and hit what the recruiter looks for, but still read as a real person with believable gaps. Never pad it to "fully qualified".

**Writer agent (N in parallel).** Rewrites `<slug>_cv_xyz.md` under the house rules, putting the JD's key terms where they count: the summary, the lead bullets and the Skills section. It also writes `<slug>_before_after.md`.

**Auditor (`cv-auditor`, Opus, high effort).** Verifies wording, facts and house rules, applies the fix list, and gives a **match % against the 85% target**, plus ATS %, recruiter %, top-5 yes/no and callback %.

The orchestrator applies the auditor's fixes, builds the file and checks that it fits on one page.

**Rounds:**
1. **Round 1:** the writer runs on Sonnet (high effort). If the auditor gives 85% or more, the job is done.
2. **Round 2 (under 85%):** the writer runs on **Opus** (high effort) with the auditor's gap list and a different approach (reordering, emphasis, wording), still with no new facts. Then the auditor runs again.
3. **Round 3 (still under 85%):** Opus lists the missing skills that would push the CV to 85%, and the main session **asks the user in tick-box tabs**: "Would you add this? Can you study it and defend it in an interview? Where does it go?" The user may already have done some of them.
   - Add only what the user ticks.
   - Opus does a final rewrite, and the auditor runs once more.
4. **Still under 85% after round 3:** deliver the CV anyway, flagged "**below target (xx%)**" with the main reason.

## Build
- Use `python3 .claude/skills/cv-pipeline/build_cv_docx.py <slug>_cv_xyz.md "<Company> Resume DD-MM.docx" 10`:
  - the file name is the company name, then "Resume", then today's date as DD-MM
  - no year and no personal name in the file name
- Check it fits one page: `python3 .claude/skills/cv-pipeline/check_one_page.py "<file>.docx"` (Windows/macOS/Linux; uses LibreOffice or Word - install LibreOffice for an exact check: libreoffice.org, or `brew install --cask libreoffice`). On Windows use `python` instead of `python3`. On macOS you can also preview with `qlmanage -t -s 1400 -o <tmp> <file>.docx` and look at the PNG. If over one page, shorten and rebuild.

## Delivery
- Send all the .docx files at once (SendUserFile in Claude Code; in other tools, list their paths).
- Then send one summary table: job, CV used, auditor match %, ATS %, recruiter %, top-5, callback %, rounds used, and a flag if it is below target.
- Add the auditor's top 3 open questions per job, as an optional single tick-box round.
- **USER, final review:** the user has the final say.
- **Log every delivered CV to the callback tracker:**
  - Append one row per CV to `tracker/cv_log.csv`: date_built (YYYY-MM-DD), company, role, cv_profile (the profile folder name, e.g. profile-a), file.
  - Commit the change. Push only if the repo is private (the push-guard hook blocks public repos).
  - The Friday cloud task uses this file to fill `cv_used` in `callbacks.csv`.
- End with a models line.

## House rules

The house rules live in one place: `.claude/CLAUDE.md`. Follow every rule there on every rewrite.
