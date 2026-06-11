#!/usr/bin/env python
# Convert the demo PDFs to PNG so they can be displayed inline
import fitz
from pathlib import Path

out_dir = Path(__file__).parent / "out"
for pdf in out_dir.glob("*.pdf"):
    doc = fitz.open(pdf)
    pix = doc.load_page(0).get_pixmap(dpi=150)
    png = pdf.with_suffix(".png")
    pix.save(png)
    print(f"  {pdf.name} -> {png.name}  ({png.stat().st_size/1024:.1f} KB)")
    doc.close()
