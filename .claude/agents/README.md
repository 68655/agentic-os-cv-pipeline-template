# agents - the team (one run = router → researcher → ats → recruiter → [user tick-boxes] → builder ↔ cv-auditor)

| Agent | Model | Role |
|---|---|---|
| router | Sonnet | splits input into jobs, picks the CV profile, flags in-between roles |
| researcher | Haiku | gets the job ad: LinkedIn lookup → careers page → ask the user |
| ats | Sonnet, high | ATS keyword match % |
| recruiter | Sonnet, high | human-style review % |
| builder | Sonnet, high (Opus on round 2) | writes the CV source |
| cv-auditor | Opus, high | verifies facts and house rules, scores vs the 85-90% target |

Jobs run in parallel at each step (a swarm). Only the main session talks to the user.
