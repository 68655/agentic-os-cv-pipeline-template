# Agentic OS CV Pipeline Template 🤖

> **Paste a job link → get a tailored one-page CV, then track your callbacks.** An AI agent team that screens like a real ATS and recruiter, **asks before adding anything**, and aims for a believable **85–90% match**, never a padded 100%.

![best with Claude Code](https://img.shields.io/badge/best%20with-Claude%20Code-d97757) ![license MIT](https://img.shields.io/badge/license-MIT-blue) ![target](https://img.shields.io/badge/match%20target-85--90%25-brightgreen) ![runs](https://img.shields.io/badge/runs-computer%20%7C%20phone-blue)

> 💡 **Best used with Claude.** Agents, hooks, skills and Remote Control (run it from your phone) are Claude Code features. Other AI agents can use it through [AGENTS.md](AGENTS.md).

---

## ⚡ How it works (you only tick boxes)

```
🔗 job link  →  🕵️ researcher  →  🧭 router  →  🤖 ATS + 👔 recruiter  →  ☑️ YOU tick skills
                                                                              ↓
              📄 "<Company> Resume DD-MM.docx"  ←  🔍 cv-auditor  ↔  ✍️ builder  (loop to 85–90%)
                                                                              ↓
                                                          📊 logged in tracker/ → weekly callback dashboard
```

1. 🔗 Paste job link(s) into Claude Code, on your computer or [from your phone](#-run-it-from-your-phone-remote-control)
2. ☑️ Tick the skills you really have (tick-boxes, one tab per job)
3. 📄 Get your CVs + a scores table. **You review and apply yourself.**

---

## ⬇️ Downloads

| Download | What's inside |
|---|---|
| 📦 [**cv-pipeline.zip**](https://github.com/68655/agentic-os-cv-pipeline-template/releases/latest/download/cv-pipeline.zip) | The full agent team: `.claude/` (agents, skills, hooks), playbooks with Jane Doe examples, memory, scripts. Unzip into a folder and open it in Claude Code. |
| 📊 [**callback-tracker.zip**](https://github.com/68655/agentic-os-cv-pipeline-template/releases/latest/download/callback-tracker.zip) | Just the callback tracker: `tracker/` (CSV files + dashboard script) and the weekly read-only Gmail callback agent prompt. |

Other ways in: the green **Code → Download ZIP** button (everything), **Use this template** (your own GitHub copy), or paste this repo's URL into Claude Code and say *"clone this and set it up"*.

---

## 🚀 Quick start

> 🔐 **Before you add your CV:** click **Use this template → Create a new repository → Private**. Never fork (forks of public repos are public). A push-guard hook blocks pushes to public repos.

**⚡ Fastest start (2 minutes):** open your private copy in Claude Code and paste **your CV + a job ad** (or a job link). On the first run it saves your CV as your profile, asks you to confirm the facts it found, then builds the tailored CV. 🎉

**🧩 Codex, Gemini CLI or another local agent:** open the folder in that tool and paste your CV + a job ad. It reads [AGENTS.md](AGENTS.md), which points it to the same rules and steps.

**🛠️ Full setup** (for phone use and the tracker):

1. **Use this template** (green button) → make your copy **private** (it will hold your CVs).
2. Replace the 👩 Jane Doe examples in `playbooks/profile-a/` and `profile-b/` with your own CVs and confirmed facts.
3. Fill in `memory/CONTEXT.md` and the "Your personal rules" section of `.claude/CLAUDE.md`.
4. Delete the example rows in `tracker/*.csv`.
5. Pick a run mode:
   - 💻 **Computer:** open the folder in Claude Code and paste a job ad, or run `./run.sh <job link>`
   - 📱 **Phone:** keep that session open with Remote Control on → [Run it from your phone](#-run-it-from-your-phone-remote-control)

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
├── 🚀 automation/            phone setup + weekly callback agent prompt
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

> ⚠️ **Hooks only run in Claude Code**. In other AI tools, [AGENTS.md](AGENTS.md) lists the same checks as manual rules.

---

## 📱 Run it from your phone (Remote Control)

Send job links from your phone; the work runs on your computer with your files.

1. On your computer, open this folder in the **Claude desktop app** (Code tab) and type `/remote-control` (or `/rc`). In a terminal: `claude remote-control`.
2. On your phone, open the **Claude app** → tap **Code** → open that session.
3. **Paste your job links.** The pipeline runs on your computer: fetch the ad, pick the CV, ATS + recruiter screening, then the **skill tick-boxes appear on your phone**. Tick, and it writes, audits and builds the one-page `.docx` files, then sends them back for you to review.

⚠️ Your computer must stay on and awake while it works. Nothing is ever sent or applied for you.

---

## 📊 Callback tracker

`tracker/` keeps every application and every CV the pipeline built, and `build_dashboard.py` draws KPIs, a status chart, the callback rate per CV and applications per week. An optional weekly cloud task reads your inbox **read-only** and updates it for you ([prompt](automation/weekly-tracker-prompt.md)).

---

## 🔁 Pick up anywhere

| Where | How |
|---|---|
| 💻 New Claude Code session | Open the folder; rules and memory load automatically |
| 📱 Phone | Claude app → Code → your Remote Control session |
| 🧩 Other AI agents | They read `AGENTS.md` |

---

## 🤝 Contributing

Better ATS notes, new hooks, tested setups for other agents: all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). **Never commit real personal data.**

## 🪟 Windows
- Install [Git for Windows](https://git-scm.com/download/win) (Claude Code needs it; hooks run in Git Bash) and Python, then `pip install -r requirements.txt`.
- macOS with Homebrew Python: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`, and start Claude from that same terminal so `python3` is the venv one.
- Run `run.cmd` (or `claude`), then type `/cv-pipeline` and paste your job link(s) inside Claude - links with `&` break on the cmd.exe command line. Use `python` where the docs say `python3`.
- Optional: install LibreOffice for the exact one-page check.
- In Codex, Gemini CLI or a plain terminal, the skill questions come as **y/n prompts one at a time** (`ask_skills.py`); in Claude Code they are tick-boxes.
