import sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_TAB_ALIGNMENT

if len(sys.argv) < 3:
    sys.exit("Usage: python3 build_cv_docx.py <cv_xyz.md> \"<Company> Resume DD-MM.docx\" [font size, default 10]")
import os, re
src, out = sys.argv[1], sys.argv[2]
try: fs = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
except ValueError: sys.exit("Font size must be a number, e.g. 10")
if not os.path.isfile(src): sys.exit(f"CV source not found: {src}")
if os.path.dirname(os.path.abspath(out)) and not os.path.isdir(os.path.dirname(os.path.abspath(out))): sys.exit(f"Output folder does not exist: {os.path.dirname(out)}")
raw = open(src, encoding="utf-8-sig", errors="replace").read()
raw = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x85\u2028\u2029\ufffe\uffff]", "", raw)
lines = [l.rstrip() for l in raw.splitlines()]
# GDPR CONSENT / "I consent..." support is kept only for users who ask for a consent line (off by default, see CV-STRUCTURE.md).
heads = {"PROFESSIONAL SUMMARY", "WORK EXPERIENCE", "SKILLS", "CERTIFICATIONS",
         "EDUCATION", "LANGUAGES", "GDPR CONSENT"}

d = Document()
sec = d.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.top_margin = sec.bottom_margin = Cm(1.0)
sec.left_margin = sec.right_margin = Cm(1.4)
right = sec.page_width - sec.left_margin - sec.right_margin

st = d.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(fs)
st.paragraph_format.space_after = Pt(0)
st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.0
lb = d.styles["List Bullet"]
lb.paragraph_format.space_after = Pt(0)
lb.font.size = Pt(fs)

section = None
first = True
for i, l in enumerate(lines):
    if not l.strip():
        continue
    if first:
        first = False
        r = d.add_paragraph().add_run(l)
        r.bold = True
        r.font.size = Pt(fs + 6)
        continue
    if l.strip().upper() in heads:
        l = section = l.strip().upper()
        p = d.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(l)
        r.bold = True
        r.font.size = Pt(fs + 1.5)
        continue
    if l.startswith("- "):
        d.add_paragraph(l[2:], style="List Bullet")
        continue
    p = d.add_paragraph()
    prev = lines[i - 1] if i else ""
    if l.startswith("I consent to the processing"):
        p.paragraph_format.space_before = Pt(6)
        p.add_run(l).font.size = Pt(7)
    elif "\t" in l:
        p.paragraph_format.tab_stops.add_tab_stop(right, WD_TAB_ALIGNMENT.RIGHT)
        company_first = section == "WORK EXPERIENCE" and prev.strip() and "\t" not in prev and not prev.startswith("- ")
        p.paragraph_format.space_before = Pt(0 if company_first else 4)
        a, b = l.split("\t", 1)
        p.add_run(a).bold = True
        p.add_run("\t" + b)
    elif section == "WORK EXPERIENCE":
        if not prev.strip():
            p.paragraph_format.space_before = Pt(4)
        p.add_run(l).italic = True
    elif section == "SKILLS" and ": " in l:
        k, v = l.split(": ", 1)
        p.add_run(k + ": ").bold = True
        p.add_run(v)
    elif section == "GDPR CONSENT":
        p.add_run(l).font.size = Pt(7)
    else:
        p.add_run(l)
d.save(out)
