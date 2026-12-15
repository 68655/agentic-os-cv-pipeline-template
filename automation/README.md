# 🚀 End-to-end automation: paste a job link, get a CV

You only **paste links, tick boxes and review**. Everything else runs in the cloud.

## 💬 How it is used
1. Open a new issue in your copy of this repo (title e.g. "Jobs 15-01").
2. Post a **comment** (not the issue description): first line `@claude run`, then one job link per line (LinkedIn or any job page). One link = one job, several = a batch. To force a CV, add it in brackets after the link: `https://... (profile-a)`.
3. A few minutes later Claude comments: CV profile chosen, ATS %, recruiter %, and a checklist of missing skills. **Edit that comment and tick only what you really have.** If an ad could not be read, it asks you to paste the text.
4. Comment `@claude continue`. It writes, audits (85-90% target, up to 3 rounds) and builds each CV, then comments with a scores table and links to `playbooks/jobs/_delivered/<Company> Resume DD-MM.docx`. Each CV is logged in `tracker/cv_log.csv`.
5. You review the CV and apply yourself. Nothing is ever sent or applied for you.

## ⭐ Option 1 (recommended): Claude cloud task on your Claude subscription - no API key
This template is built for Claude: agents, hooks and skills are Claude Code features.
1. Install the **Claude GitHub App** on your repo (github.com/apps/claude, or run `/install-github-app` in Claude Code).
2. At **claude.ai/code/routines** create a scheduled task ("routine"):
   - repo: your copy of this repo · model: Sonnet · tools: Bash, Read, Write, Edit, Glob, Grep, Agent, WebSearch, WebFetch
   - connectors: **Firecrawl** (reads LinkedIn job ads; connect it at claude.ai → Settings → Connectors). Without it, paste the job text into the comment instead of a link.
   - prompt: paste [`issue-trigger-prompt.md`](issue-trigger-prompt.md), replacing `<OWNER>` with your GitHub username and `cv-pipeline` with your repo's name
   - trigger: **GitHub → `issue_comment.created`** on your repo
3. Optional weekly tracker: a second task, scheduled e.g. Fridays 18:00, connector **Gmail only** (the prompt tells it to stay read-only), prompt [`weekly-tracker-prompt.md`](weekly-tracker-prompt.md).

Runs count against your Claude plan's usage limits. If a run stops with "usage limit", comment again after it resets.

## ⚙️ Option 2: a GitHub Actions workflow (any agent with an Actions integration)
Use this if you want the run inside GitHub Actions, or you use another AI agent. Rules for every agent:
- Trigger on `issue_comment` (`types: [created]`), only for comments **by you** (the repo owner), and only when the comment **starts with** `@claude run` / `@claude continue` (or your agent's own keyword).
- Give the job `permissions: contents: write, issues: write`, check out the repo, and pass the same prompt as [`issue-trigger-prompt.md`](issue-trigger-prompt.md).
- Store credentials as **repository secrets** (Settings → Secrets and variables → Actions), never in the YAML.
- Pick **one** trigger method. Option 1 and Option 2 both listening for `@claude` would run twice.

**Claude** - official action `anthropics/claude-code-action@v1`:
```yaml
# .github/workflows/cv-pipeline.yml
name: CV pipeline
on:
  issue_comment:
    types: [created]
jobs:
  cv:
    # only the repo owner can trigger runs (public repos: anyone can comment)
    if: github.event.comment.user.login == github.repository_owner && (startsWith(github.event.comment.body, '@claude run') || startsWith(github.event.comment.body, '@claude continue'))
    runs-on: ubuntu-latest
    permissions: { contents: write, issues: write, id-token: write }
    steps:
      - uses: actions/checkout@v4
      - uses: anthropics/claude-code-action@v1
        with:
          # Subscription (Pro/Max): run `claude setup-token` locally, save it as secret CLAUDE_CODE_OAUTH_TOKEN
          claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
          # OR pay-per-use API: anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: |
            <paste the prompt from automation/issue-trigger-prompt.md>
          claude_args: |
            --allowedTools "Bash(gh issue comment:*),Bash(gh api:*),Bash(git add:*),Bash(git commit:*),Bash(git push origin main),Bash(pip install -r requirements.txt),Bash(python3 .claude/skills/cv-pipeline/build_cv_docx.py:*),Bash(python3 .claude/skills/cv-pipeline/check_one_page.py:*),WebFetch,WebSearch"
```
Check the action's README for the current input names before you rely on this.

**Other agents** (Gemini CLI, OpenAI Codex and others publish their own GitHub Actions): follow their official action's docs, use the same trigger, permissions and prompt, and store their API key as a secret. They read [`AGENTS.md`](../AGENTS.md) instead of `.claude/`; Claude Code hooks won't run there, so AGENTS.md lists those checks as rules. Job-ad fetching needs a web tool in that agent (or paste the ad text into the comment).
