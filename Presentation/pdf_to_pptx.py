#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pdf_to_pptx.py — Convierte un PDF (p. ej. tu Beamer compilado) en un
.pptx donde cada diapositiva es la página en formato VECTORIAL (SVG), con una
imagen PNG de respaldo. Resultado:

  • Resolución infinita: al ser vector, ecuaciones y símbolos se ven perfectos
    a cualquier zoom (no hay que elegir DPI para lo que se ve en pantalla).
  • Idéntico en cualquier PC: pdftocairo pasa el texto a trazados, así que no
    depende de que Montserrat/FontAwesome estén instaladas.
  • Editable en PowerPoint: clic derecho sobre la diapositiva →
    «Convertir en forma» / Desagrupar (Ctrl+Mayús+G) → se vuelve formas
    vectoriales editables (mover, recolorear, borrar). El texto queda como
    contorno vectorial, no como caracteres (es el precio de conservar las
    ecuaciones intactas).

Requisitos (Ubuntu):
    sudo apt install poppler-utils        # aporta pdftocairo y pdfinfo
    pip install python-pptx

Uso:
    python pdf_to_pptx.py presentation.pdf
    python pdf_to_pptx.py presentation.pdf -o defensa.pptx
    python pdf_to_pptx.py presentation.pdf --dpi 300   # respaldo PNG
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu
from pptx.oxml.ns import qn
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

EMU_PER_PT = 12700  # 1 punto PostScript = 12700 EMU
SVG_EXT_URI = "{96DAC541-7B7A-43D3-8B79-37D633B846F1}"
SVG_NS = "http://schemas.microsoft.com/office/drawing/2016/SVG/main"


def run(cmd: list[str]) -> None:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"[error] Falló: {' '.join(cmd)}\n{r.stderr}")


def info_pdf(pdf: Path) -> tuple[int, float, float]:
    """Devuelve (nº de páginas, ancho_pt, alto_pt) leídos de pdfinfo."""
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    paginas = int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))
    w, h = re.search(r"^Page size:\s+([\d.]+)\s+x\s+([\d.]+)", out, re.M).groups()
    return paginas, float(w), float(h)


def incrustar_svg(slide, png: Path, svg: Path, w: Emu, h: Emu, idx: int) -> None:
    """Añade la página como imagen a pantalla completa: PNG con svgBlip vectorial."""
    pic = slide.shapes.add_picture(str(png), 0, 0, w, h)

    # El SVG no lo entiende PIL, así que se añade como parte de imagen a mano.
    partname = PackURI(f"/ppt/media/imgvec{idx}.svg")
    svg_part = Part(partname, "image/svg+xml",
                    package=slide.part.package, blob=svg.read_bytes())
    svg_rId = slide.part.relate_to(svg_part, RT.IMAGE)

    # Inyectar <asvg:svgBlip> dentro del <a:blip> del PNG.
    blip = pic._element.blipFill.find(qn("a:blip"))
    extLst = blip.makeelement(qn("a:extLst"), {})
    ext = extLst.makeelement(qn("a:ext"), {"uri": SVG_EXT_URI})
    svgBlip = ext.makeelement(f"{{{SVG_NS}}}svgBlip", {qn("r:embed"): svg_rId})
    ext.append(svgBlip)
    extLst.append(ext)
    blip.append(extLst)


def convertir(pdf: Path, salida: Path, dpi: int) -> None:
    n, w_pt, h_pt = info_pdf(pdf)
    print(f"[info] {n} páginas · {w_pt:.0f}x{h_pt:.0f} pt "
          f"(relación {w_pt/h_pt:.3f}:1)")

    prs = Presentation()
    prs.slide_width = Emu(round(w_pt * EMU_PER_PT))   # tamaño exacto del PDF
    prs.slide_height = Emu(round(h_pt * EMU_PER_PT))  # → sin deformar
    blank = prs.slide_layouts[6]

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i in range(1, n + 1):
            svg = tmp / f"p{i}.svg"
            pngbase = tmp / f"p{i}"
            # una página cada vez → determinista
            run(["pdftocairo", "-svg", "-f", str(i), "-l", str(i),
                 str(pdf), str(svg)])
            run(["pdftocairo", "-png", "-r", str(dpi), "-singlefile",
                 "-f", str(i), "-l", str(i), str(pdf), str(pngbase)])
            slide = prs.slides.add_slide(blank)
            incrustar_svg(slide, pngbase.with_suffix(".png"), svg,
                          prs.slide_width, prs.slide_height, i)
            print(f"  · diapositiva {i}/{n}", end="\r", flush=True)

    prs.save(str(salida))
    print(f"\n[ok] Guardado → {salida}  ({salida.stat().st_size/1e6:.1f} MB)")
    print("     En PowerPoint: clic derecho → «Convertir en forma» para editar.")


def main() -> None:
    p = argparse.ArgumentParser(
        description="Convierte un PDF en un PPTX vectorial (SVG nativo por página).")
    p.add_argument("pdf", help="PDF de entrada (tu Beamer compilado)")
    p.add_argument("-o", "--output", default=None,
                   help="PPTX de salida (por defecto: <nombre>.pptx)")
    p.add_argument("--dpi", type=int, default=300,
                   help="Resolución del PNG de respaldo (por defecto 300)")
    args = p.parse_args()

    for exe in ("pdftocairo", "pdfinfo"):
        if not shutil.which(exe):
            sys.exit(f"[error] Falta «{exe}». Instala: sudo apt install poppler-utils")

    pdf = Path(args.pdf)
    if not pdf.is_file():
        sys.exit(f"[error] No existe: {pdf}")
    salida = Path(args.output) if args.output else pdf.with_suffix(".pptx")

    convertir(pdf, salida, args.dpi)


if __name__ == "__main__":
    main()
