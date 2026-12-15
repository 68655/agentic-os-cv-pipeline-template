# How real ATSs and recruiters screen CVs (research notes, Dec 2026)

## ATS: stages, not a single keyword score
- Five stages: apply → parse (CV becomes structured fields) → screen (knockout questions) → recruiter search & AI ranking → human review. Parsing is where format matters; search/ranking is where wording matters. (goresumego.com, "How ATS software works")
- Almost no ATS auto-rejects for CV content; knockout questions on the form (work authorisation, location, required licence, salary, language) cause most instant rejections and run before the CV is parsed. (rankid.dev ATS list 2026; hirecarta.com "The truth about ATS scores")
- Vendors grade, they don't give 0-100: Workday HiredScore grades A-D with an LLM "fit and gap" check against each basic and preferred qualification; Workday Skills Cloud normalises skills against ~50,000 skills (Strong/Good/Fair/Low match); Greenhouse Talent Matching gives tiers; Ashby marks each criterion Meets / Does not meet; Oracle 0-3 stars. Humans make final decisions. (hirecarta.com, citing vendor docs)
- Taleo/SuccessFactors parse strictly (two columns break them); Greenhouse/Lever barely parse - a human opens the file; Lever search matches word variants but not acronyms, so write both forms. (rankid.dev; toptal.com ATS guide)
- iCIMS: upload is parsed into profile fields; "Initial DNQ" status for failing screening questions; Candidate Ranking (Role Fit) ranks, does not reject; the skills list is built from the whole CV text, so a skill proven in a role outweighs one only listed. (resumeadapter.com iCIMS guide)
- Recruiters search with Boolean strings, e.g. "financial analyst" AND (SQL OR Tableau) AND CPA - CVs using other words for the same thing may not appear. (goresumego.com)

## Recruiter: fast scan, then criteria
- Ladders eye-tracking study (2018): initial screen ~7.4 s (6 s in 2012). Eyes go to job titles, employers, dates, education and section headers; cluttered layouts and keyword stuffing do worse; F-pattern reading. (HR Dive 2018; Ladders study PDF)
- Good screening uses objective criteria set before reading, the same for every candidate, and checks progression, gaps and fit. (Boundless glossary; Sapia "Resume screening")
- Structured criteria predict performance better than unstructured judgement (structured interview validity .42 vs .19 unstructured, Sackett et al. 2022); years of experience is a weak predictor. (Sapia)
