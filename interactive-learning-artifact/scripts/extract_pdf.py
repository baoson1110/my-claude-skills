#!/usr/bin/env python3
"""Stage 0 fallback when `pdftotext -layout` is not installed.

    ~/.local/share/ila-tools/venv/bin/python extract_pdf.py book.pdf source.txt

Writes plain text page by page (PyMuPDF, reading order), with a form-feed
between pages like pdftotext. Then locate the chapter's line range in
source.txt by its heading (the first hit is usually the table of contents).
"""
import sys
import pymupdf

src, out = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
with open(out, "w", encoding="utf-8") as f:
    for i, page in enumerate(doc):
        f.write(page.get_text("text", sort=True))
        f.write("\f\n")
print(f"{len(doc)} pages -> {out}")
