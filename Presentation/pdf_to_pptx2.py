#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convierte un PDF (p. ej. el generado con LaTeX/Beamer) en un .pptx rasterizando
CADA PÁGINA como una imagen a pantalla completa.

Así las ecuaciones, símbolos, fuentes y diagramas TikZ salen EXACTAMENTE igual
que en el PDF —son la página ya renderizada—, sin que ningún conversor los
reinterprete mal. Contrapartida: las diapositivas son imágenes, no texto
editable en PowerPoint (para defender una presentación suele ser lo que quieres,
y las notas del orador siguen funcionando: puedes pasarle luego notes_to_pptx.py).

Requisitos:
    pip install PyMuPDF python-pptx

Uso:
    python pdf_to_pptx2.py presentation.pdf
    python pdf_to_pptx2.py presentation.pdf -o defensa.pptx --dpi 300
    python pdf_to_pptx2.py presentation.pdf --jpg      # imágenes JPG (archivo más ligero)
"""

import argparse
from pathlib import Path

import fitz  # PyMuPDF
from pptx import Presentation
from pptx.util import Emu

EMU_PER_PT = 12700  # 1 punto PDF (1/72") = 12700 EMU


def pdf_a_pptx(pdf_path: Path, pptx_path: Path, dpi: int = 300, jpg: bool = False) -> None:
    doc = fitz.open(str(pdf_path))
    prs = Presentation()

    # Tamaño de diapositiva = tamaño de la página del PDF (conserva el aspecto exacto)
    r0 = doc[0].rect
    prs.slide_width = Emu(round(r0.width * EMU_PER_PT))
    prs.slide_height = Emu(round(r0.height * EMU_PER_PT))

    blank = prs.slide_layouts[6]  # diapositiva en blanco
    img_dir = pptx_path.with_name(pptx_path.stem + "_paginas")
    img_dir.mkdir(exist_ok=True)

    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)
    ext = "jpg" if jpg else "png"

    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        img = img_dir / f"page-{i:03d}.{ext}"
        pix.save(str(img), jpg_quality=90) if jpg else pix.save(str(img))
        slide = prs.slides.add_slide(blank)
        # Imagen a pantalla completa (el aspecto coincide -> sin deformar)
        slide.shapes.add_picture(str(img), 0, 0,
                                 width=prs.slide_width, height=prs.slide_height)

    prs.save(str(pptx_path))
    n = len(doc)
    doc.close()
    size_mb = pptx_path.stat().st_size / 1e6
    print(f"[ok] {n} diapositivas → {pptx_path}  ({dpi} dpi, {ext.upper()}, {size_mb:.1f} MB)")
    print(f"     imágenes intermedias en: {img_dir}/")


def main() -> None:
    p = argparse.ArgumentParser(
        description="Convierte un PDF (LaTeX/Beamer) en .pptx rasterizando cada página.")
    p.add_argument("pdf", help="PDF de entrada")
    p.add_argument("-o", "--output", default=None,
                   help="Fichero .pptx de salida (por defecto: <nombre>.pptx)")
    p.add_argument("--dpi", type=int, default=300,
                   help="Resolución de rasterizado (por defecto 300; sube a 400 para más nitidez)")
    p.add_argument("--jpg", action="store_true",
                   help="Usar JPG en vez de PNG (archivo más ligero; peor para líneas/ecuaciones)")
    args = p.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.is_file():
        raise SystemExit(f"[error] No existe el PDF: {pdf_path}")
    pptx_path = Path(args.output) if args.output else pdf_path.with_suffix(".pptx")

    pdf_a_pptx(pdf_path, pptx_path, dpi=args.dpi, jpg=args.jpg)


if __name__ == "__main__":
    main()
