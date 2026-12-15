# 🚀 Automation: phone flow + weekly callback agent

You only **paste links, tick boxes and review**. Everything else runs on your computer.

## 📱 Send jobs from your phone (Remote Control)
1. On your computer, open your copy of this repo in the **Claude desktop app** (Code tab) and type `/remote-control` (or `/rc`). In a terminal: `claude remote-control` from the repo folder.
2. On your phone: **Claude app → Code →** open that session.
3. Paste one job link per line (LinkedIn or any job page). One link = one job, several = a batch. To force a CV, add it in brackets after the link: `https://... (profile-a)`.
4. Tick the skills you really have in the tick-box tabs (one tab per job). Unticked = stays off the CV.
5. The pipeline writes, audits (85-90% target, up to 3 rounds) and builds each CV into `playbooks/jobs/_delivered/<Company> Resume DD-MM.docx`, logs it in `tracker/cv_log.csv`, and sends the files back to you.
6. You review the CV and apply yourself. Nothing is ever sent or applied for you.

Keep the computer on and awake. Runs count against your Claude plan's usage limits; if one stops with "usage limit", continue after it resets.

## 📊 Optional: weekly callback tracker (cloud task, no API key)
At **claude.ai/code/routines** create a scheduled task, e.g. Fridays 18:00, repo: your copy of this repo, connector **Gmail only** (the prompt tells it to stay read-only), prompt [`weekly-tracker-prompt.md`](weekly-tracker-prompt.md). It reads application replies, updates `tracker/callbacks.csv` and rebuilds the dashboard.
