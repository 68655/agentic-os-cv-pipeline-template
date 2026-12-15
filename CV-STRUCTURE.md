# 📄 CV structure (every CV follows this)

**One page. Calibri 10 pt. Single column, no tables, no photos, no icons.** Built by `.claude/skills/cv-pipeline/build_cv_docx.py`.

## Section order
```
FULL NAME
City, Country | email | phone

PROFESSIONAL SUMMARY
<Exact current job title> with experience in <current role, matched to the job ad>. <Technical background from the previous job>, <customer service>, <AI use>.

WORK EXPERIENCE
<Current job title><TAB>MM/YYYY - Present
<Company>, <City>
- <bullet 1 - lead bullet, strongest result>
- <bullet 2>
- <bullet 3>
- <bullet 4>
<Previous job title><TAB>MM/YYYY - MM/YYYY
<Company>, <City>
- <bullet 1>
- <bullet 2>
- <bullet 3>
<Older job title><TAB>MM/YYYY - MM/YYYY
<Company>, <City>
- <bullet 1>
- <bullet 2>

SKILLS
<Group>: <skill>, <skill>, <skill>
AI and Tools: <tool>, <tool>
Languages: English C1, German B2

CERTIFICATIONS
<Exact certificate name as on the certificate>

EDUCATION
<Degree><TAB>MM/YYYY - MM/YYYY
<University>, <City> | GPA x.x/5.0
```

## Rules
| Part | Rule |
|---|---|
| 📝 Summary | Starts with the **exact current job title** + "with experience in…". 2 sentences, **40–55 words**. Order: current role → technical background → customer service → AI. No years of experience, no "Brings", no "backed by". |
| 💼 Jobs | Title and dates on one line (`Title<TAB>MM/YYYY - MM/YYYY`), company on the next line. |
| 🔢 Bullets | **Max 4 per job.** Current and previous job: 3–4. Older jobs: 2–3. |
| ✍️ Bullet style | XYZ: "Accomplished X, as measured by Y, by doing Z". Strong verbs, never "responsible for", "helped with", "assisted". **Present tense** for the current job, **past tense** for the others. Max 2–3 tools or terms per bullet. |
| 🔢 Numbers | Only real ones. A headline figure appears once (in the current job's lead bullet). |
| 🧰 Skills | Grouped lines, **no brackets** (no levels, no sub-lists). Jargon lists go here, not in bullets. |
| 🌍 Languages | CEFR level, no brackets: "English C1, German B2". |
| 🎓 Certifications | Exact name as printed on the certificate. |
| 🚫 Never | GDPR/consent line (unless asked), photo, second page, two columns, copied job-ad sentences. |
| 💾 File name | `<Company> Resume DD-MM.docx` (no year, no name). |
