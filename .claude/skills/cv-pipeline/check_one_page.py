"""Check that a built CV fits on one page - works on Windows, macOS and Linux.
Usage: python check_one_page.py "<Company> Resume DD-MM.docx"
Tries, in order: LibreOffice (any OS) -> Microsoft Word via docx2pdf (Windows/macOS) -> word-count estimate.
Exit 0 = one page, 1 = longer than one page, 2 = could not check exactly (estimate printed), 3 = file missing or not a .docx."""
import os, re, shutil, subprocess, sys, tempfile

def pages_from_pdf(pdf):
    data = open(pdf, "rb").read()
    n = len(re.findall(rb"/Type\s*/Page[^s]", data))
    return n or None

def via_libreoffice(docx, tmp):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    for p in (r"C:\Program Files\LibreOffice\program\soffice.exe", r"C:\Program Files (x86)\LibreOffice\program\soffice.exe", "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if not exe and os.path.exists(p): exe = p
    if not exe: return None
    try: subprocess.run([exe, "--headless", "--convert-to", "pdf", "--outdir", tmp, docx], capture_output=True, timeout=120)
    except (subprocess.TimeoutExpired, OSError): return None
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(docx))[0] + ".pdf")
    return pages_from_pdf(pdf) if os.path.exists(pdf) else None

def via_word(docx, tmp):
    try: from docx2pdf import convert  # pip install docx2pdf (needs Microsoft Word)
    except ImportError: return None
    pdf = os.path.join(tmp, "cv.pdf")
    try: convert(docx, pdf)
    except Exception: return None
    return pages_from_pdf(pdf) if os.path.exists(pdf) else None

def estimate(docx):
    from docx import Document
    words = sum(len(p.text.split()) for p in Document(docx).paragraphs)
    return words

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    docx = os.path.abspath(sys.argv[1])
    with tempfile.TemporaryDirectory() as tmp:
        n = via_libreoffice(docx, tmp) or via_word(docx, tmp)
    if n:
        print(f"{n} page(s)"); sys.exit(0 if n == 1 else 1)
    try: w = estimate(docx)
    except Exception as e:
        print(f"Could not read {docx}: {e}"); sys.exit(3)
    print(f"No LibreOffice or Word found - estimate only: {w} words ({'likely one page' if w <= 650 else 'likely MORE than one page'}). Install LibreOffice for an exact check.")
    sys.exit(2)
