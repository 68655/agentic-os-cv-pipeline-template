---
name: jd-fetch
description: Fetch job descriptions from job links (LinkedIn or others) for the CV pipeline - plan A LinkedIn lookup, plan B company careers page, plan C ask the user to paste.
---
Spawn one `researcher` agent per link (Haiku), in parallel. Collect results. For any NEEDS_PASTE, ask the user (or comment on the GitHub issue) for the job text and continue the other jobs meanwhile.
