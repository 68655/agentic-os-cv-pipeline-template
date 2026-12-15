# Agentic OS CV Pipeline Template 🤖

> **Paste a job link → get a tailored one-page CV, then track your callbacks.** An AI agent team that screens like a real ATS and recruiter, **asks before adding anything**, and aims for a believable **85–90% match**, never a padded 100%.

![best with Claude Code](https://img.shields.io/badge/best%20with-Claude%20Code-d97757) ![license MIT](https://img.shields.io/badge/license-MIT-blue) ![target](https://img.shields.io/badge/match%20target-85--90%25-brightgreen) ![runs](https://img.shields.io/badge/runs-cloud%20%7C%20local-blue)

> 💡 **Best used with Claude.** Agents, hooks, skills and the no-API-key cloud automation are Claude Code features. Other AI agents can use it through [AGENTS.md](AGENTS.md) and their own GitHub Actions (see [automation](automation/README.md)).

---

## ⚡ How it works (you only tick boxes)

```
🔗 job link  →  🕵️ researcher  →  🧭 router  →  🤖 ATS + 👔 recruiter  →  ☑️ YOU tick skills
                                                                              ↓
              📄 "<Company> Resume DD-MM.docx"  ←  🔍 cv-auditor  ↔  ✍️ builder  (loop to 85–90%)
                                                                              ↓
                                                          📊 logged in tracker/ → weekly callback dashboard
```

1. 💬 Open an issue, comment **`@claude run`** + job link(s)
2. ☑️ Claude posts scores + a skills checklist → tick what you really have
3. 💬 Comment **`@claude continue`**
4. 📄 Get your CVs + a scores table. **You review and apply yourself.**

---

## 🚀 Quick start

> 🔐 **Before you add your CV:** click **Use this template → Create a new repository → Private**. Never fork (forks of public repos are public). A push-guard hook blocks pushes to public repos.

**⚡ Fastest start (2 minutes):** open your private copy in Claude Code and paste **your CV + a job ad** (or a job link). On the first run it saves your CV as your profile, asks you to confirm the facts it found, then builds the tailored CV. 🎉

**🧩 Codex, Gemini CLI or another local agent (no GitHub Action needed):** open the folder in that tool and paste your CV + a job ad. It reads [AGENTS.md](AGENTS.md), which points it to the same rules and steps.

**🛠️ Full setup** (for the cloud automation and the tracker):

1. **Use this template** (green button) → make your copy **private** (it will hold your CVs).
2. Replace the 👩 Jane Doe examples in `playbooks/profile-a/` and `profile-b/` with your own CVs and confirmed facts.
3. Fill in `memory/CONTEXT.md` and the "Your personal rules" section of `.claude/CLAUDE.md`.
4. Delete the example rows in `tracker/*.csv`.
5. Pick a run mode:
   - 💻 **Local:** open the folder in Claude Code and paste a job ad, or run `./run.sh <job link>`
   - ☁️ **Cloud, end to end:** set up the GitHub issue trigger → [automation/README.md](automation/README.md)

🧰 Building .docx files needs Python 3 + `pip install python-docx`.

---

## 🤖 The agent team

| | Agent | Model | Job |
|---|---|---|---|
| 🧭 | **router** | Sonnet | Picks the CV profile; single job or batch |
| 🕵️ | **researcher** | Haiku | Gets the job ad: LinkedIn → careers page → asks you. Translates non-English ads 🌍 |
| 🤖 | **ats** | Sonnet · high | Simulates a real ATS: detects the system, parse check, knockouts, Boolean searches, A–D fit-and-gap grade. Unknown system → **Workday + eRecruiter hybrid** |
| 👔 | **recruiter** | Sonnet · high | 7-second scan 👀, then a structured scorecard, red flags, top-5 decision |
| ✍️ | **builder** | Sonnet → Opus | Writes the CV from confirmed facts only |
| 🔍 | **cv-auditor** | Opus · high | Checks every house rule, scores against 85–90% |

⚙️ ATS + recruiter run as a **swarm**: one pair per job, all jobs in parallel.
📚 Their knowledge is in [`references/`](.claude/agents/references/ats-and-recruiter-research.md), so there's no web search on every run.

---

## 🗂️ What's inside

```
agentic-os-cv-pipeline-template/
├── 📘 README.md · 🤝 CONTRIBUTING.md · ⚖️ LICENSE
├── 🧩 AGENTS.md              same rules for Codex, Cursor, Gemini CLI…
├── ▶️ run.sh                 ./run.sh <job links>  (local start)
├── ⚙️ .claude/
│   ├── 📜 CLAUDE.md          house rules (+ your personal rules)
│   ├── 🔐 settings.json      permissions + hooks
│   ├── 🤖 agents/            the team above + 📚 references/
│   ├── 🪝 hooks/             automatic guardrails
│   └── 🧰 skills/            cv-pipeline · cv-review · jd-fetch
├── 🚀 automation/            GitHub issue flow, cloud-task prompts, GitHub Actions guide
├── 🧠 memory/                CONTEXT.md (read first) + rules
├── 📁 playbooks/
│   ├── 👩 profile-a/ · profile-b/   base CV + confirmed facts (Jane Doe examples)
│   └── 💼 jobs/<slug>/              one folder per job (+ _delivered/ .docx)
└── 📊 tracker/               callbacks.csv · cv_log.csv · build_dashboard.py → dashboard.html
```

---

## 🛡️ House rules (the short version)

- ✅ Only **confirmed facts**. Never invent numbers, dates or skills
- ☑️ **Always ask** before adding a missing skill
- 📝 Summary opens with your exact current title, 40–55 words
- 🔢 Max **4 bullets** per job, XYZ style, one page, Calibri 10
- 🚫 No brackets in Skills · file name `<Company> Resume DD-MM.docx`

📄 Exact layout with a skeleton: [CV-STRUCTURE.md](CV-STRUCTURE.md) · Full list: [.claude/CLAUDE.md](.claude/CLAUDE.md)

---

## 🪝 Automatic guardrails (Claude Code only)

| Hook | What it does |
|---|---|
| 🚀 session-start | Loads memory + project context |
| 🛑 pre-tool-use | Blocks GDPR lines and brackets in Skills |
| 🔎 post-tool-use | After a build: summary 40–55 words, max 4 bullets per job |
| 🧹 stop | Reminds you to log the CV and commit |

> ⚠️ **Hooks only run in Claude Code** (local sessions and cloud runs). In other AI tools, [AGENTS.md](AGENTS.md) lists the same checks as manual rules.

---

## 📊 Callback tracker

`tracker/` keeps every application and every CV the pipeline built, and `build_dashboard.py` draws KPIs, a status chart, the callback rate per CV and applications per week. An optional weekly cloud task reads your inbox **read-only** and updates it for you ([prompt](automation/weekly-tracker-prompt.md)).

---

## 🔁 Pick up anywhere

| Where | How |
|---|---|
| 💻 New Claude Code session | Open the folder; rules and memory load automatically |
| ☁️ Cloud | Comment `@claude run` on an issue |
| 🧩 Other AI agents | They read `AGENTS.md`; GitHub Actions setup in [automation](automation/README.md) |

---

## 🤝 Contributing

Better ATS notes, new hooks, tested setups for other agents: all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). **Never commit real personal data.**

## 🪟 Windows
- Install [Git for Windows](https://git-scm.com/download/win) (Claude Code needs it; hooks run in Git Bash) and Python, then `pip install -r requirements.txt`.
- macOS with Homebrew Python: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`, and start Claude from that same terminal so `python3` is the venv one.
- Run `run.cmd` (or `claude`), then type `/cv-pipeline` and paste your job link(s) inside Claude - links with `&` break on the cmd.exe command line. Use `python` where the docs say `python3`.
- Optional: install LibreOffice for the exact one-page check.
- In Codex, Gemini CLI or a plain terminal, the skill questions come as **y/n prompts one at a time** (`ask_skills.py`); in Claude Code they are tick-boxes.
