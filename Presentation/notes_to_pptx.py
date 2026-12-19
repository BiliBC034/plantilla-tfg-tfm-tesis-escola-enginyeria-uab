#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Añade a cada diapositiva de un .pptx las notas del orador tomadas de un guion en
Markdown (.md).

Formato esperado del guion (como en guion.md):

    ## 1 — Portada · (0:00–0:25)

    Buenos días. Soy ... y presento mi trabajo...

    ## 2 — Motivación · (0:25–1:35)

    El porqué. Hoy casi todo...

Reglas de parseo:
  - Cada cabecera de nivel 2 que empiece por un número («## 3 — ...») marca el
    inicio de una diapositiva; ese número es el índice de la diapositiva (1 = la
    primera del .pptx).
  - Todo el texto hasta la siguiente cabecera (o hasta un separador «---» / una
    cabecera de otro nivel como «### ...») son las notas de esa diapositiva.
  - El preámbulo (título, cita con «>», etc.) que va ANTES de «## 1» y las
    secciones finales tipo «### Notas de tiempo» se ignoran automáticamente.

Uso:
    python notes_to_pptx.py                          # usa presentacion.pptx + guion.md
    python notes_to_pptx.py presentacion.pptx guion.md
    python notes_to_pptx.py presentacion.pptx guion.md -o salida.pptx
    python notes_to_pptx.py --in-place               # sobrescribe el .pptx original
"""

import argparse
import re
import sys
from pathlib import Path

from pptx import Presentation

# Cabecera de diapositiva: "## <número> ..." (admite guion largo — o normal -)
HEADER_RE = re.compile(r"^\s*##\s+(\d+)\b")
# Cualquier cabecera Markdown (#, ##, ###...) usada para cortar el cuerpo
ANY_HEADER_RE = re.compile(r"^\s*#{1,6}\s")


def parse_guion(md_text: str) -> dict[int, str]:
    """Devuelve {numero_diapositiva: texto_de_notas} a partir del guion Markdown."""
    notas: dict[int, list[str]] = {}
    actual: int | None = None

    for linea in md_text.splitlines():
        m = HEADER_RE.match(linea)
        if m:
            actual = int(m.group(1))
            notas[actual] = []
            continue

        if actual is None:
            continue  # aún estamos en el preámbulo

        # Un separador "---" o una cabecera de otro nivel cierra la sección actual
        if linea.strip() == "---" or ANY_HEADER_RE.match(linea):
            actual = None
            continue

        notas[actual].append(linea)

    # Unir líneas y quitar líneas en blanco sobrantes al principio y al final
    resultado: dict[int, str] = {}
    for num, lineas in notas.items():
        while lineas and not lineas[0].strip():
            lineas.pop(0)
        while lineas and not lineas[-1].strip():
            lineas.pop()
        resultado[num] = "\n".join(lineas)
    return resultado


def añadir_notas(pptx_in: Path, md_in: Path, pptx_out: Path) -> None:
    notas = parse_guion(md_in.read_text(encoding="utf-8"))
    if not notas:
        sys.exit(f"[error] No se encontró ninguna sección «## N ...» en {md_in}")

    prs = Presentation(str(pptx_in))
    n_diapos = len(prs.slides)

    puestas, vacias = 0, []
    for i, slide in enumerate(prs.slides, start=1):
        texto = notas.get(i)
        if texto:  # hay notas para esta diapositiva
            slide.notes_slide.notes_text_frame.text = texto
            puestas += 1
        elif i not in notas:
            vacias.append(i)  # no hay entrada en el guion para esta diapositiva

    prs.save(str(pptx_out))

    # Resumen
    print(f"[ok] {puestas}/{n_diapos} diapositivas con notas → {pptx_out}")
    if vacias:
        print(f"[aviso] Sin texto en el guion para las diapositivas: "
              f"{', '.join(map(str, vacias))}")
    sobran = sorted(n for n in notas if n > n_diapos)
    if sobran:
        print(f"[aviso] El guion tiene secciones sin diapositiva "
              f"(el .pptx solo tiene {n_diapos}): {', '.join(map(str, sobran))}")


def main() -> None:
    p = argparse.ArgumentParser(
        description="Añade las notas de un guion .md a las diapositivas de un .pptx.")
    p.add_argument("pptx", nargs="?", default="presentacion.pptx",
                   help="Presentación de entrada (por defecto: presentacion.pptx)")
    p.add_argument("md", nargs="?", default="guion.md",
                   help="Guion en Markdown (por defecto: guion.md)")
    p.add_argument("-o", "--output", default=None,
                   help="Fichero de salida (por defecto: <nombre>_con_notas.pptx)")
    p.add_argument("--in-place", action="store_true",
                   help="Sobrescribe el .pptx de entrada en lugar de crear uno nuevo")
    args = p.parse_args()

    pptx_in = Path(args.pptx)
    md_in = Path(args.md)
    for f in (pptx_in, md_in):
        if not f.is_file():
            sys.exit(f"[error] No existe el fichero: {f}")

    if args.in_place:
        pptx_out = pptx_in
    elif args.output:
        pptx_out = Path(args.output)
    else:
        pptx_out = pptx_in.with_name(f"{pptx_in.stem}_con_notas{pptx_in.suffix}")

    añadir_notas(pptx_in, md_in, pptx_out)


if __name__ == "__main__":
    main()
