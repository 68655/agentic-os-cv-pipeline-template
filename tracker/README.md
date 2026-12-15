# 📊 Callback tracker

| File | What it is |
|---|---|
| `callbacks.csv` | every application: date, company, role, CV used, status, last update, notes |
| `cv_log.csv` | every CV the pipeline built (the pipeline appends here) - lets the tracker know which CV went to which job |
| `build_dashboard.py` | `python3 build_dashboard.py` → `dashboard.html` (KPIs, status chart, callback rate per CV, applications per week) |

Statuses: `Interview`, `In process` (both count as callbacks), `No reply yet`, `Rejected`, `Check`.
`cv_used`: `<profile folder> (pipeline)` (e.g. `profile-a (pipeline)`) when found in `cv_log.csv`, otherwise a guess like `profile-a - not sure`. Run the script from inside `tracker/`: `cd tracker && python3 build_dashboard.py` (Windows: `python build_dashboard.py`). `dashboard.html` is generated - not committed.

Delete the example rows before you start. To update it automatically every week from your inbox, see `automation/weekly-tracker-prompt.md` (Claude cloud task with a read-only Gmail connector).

After you apply, add a row to `callbacks.csv`, e.g.:
`2026-01-15,Example Corp,Support Specialist,profile-a (pipeline),No reply yet,2026-01-15,`
