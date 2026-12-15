# 📁 playbooks - your CV material
- `profile-*/` - one base CV + confirmed facts per kind of role you apply for (start with the Jane Doe examples, replace them with yours).
- `jobs/<slug>/` - created by the pipeline, one folder per job: `_jd.txt`, `_cv.txt`, `_facts.md`, `_screening.md`, `_cv_xyz.md`, `_before_after.md`. Slugs run a_, b_, … aa_, ab_ …
- `jobs/_delivered/` - built .docx files, named "<Company> Resume DD-MM.docx".
When you tick a new skill, it is added to the job's `_facts.md` AND the profile's `facts.md`.
