#!/usr/bin/env python3
r"""
strip_comments.py — Genera copias SIN comentarios de los .tex del trabajo.

Recorre todas las carpetas de capítulos (Chapter1, Chapter2, ... el número es
indefinido) y la carpeta Appendix, y por cada fichero `.tex` crea, EN LA MISMA
CARPETA, una copia con los comentarios LaTeX eliminados y el nombre cambiado
(sufijo `_sin_comentarios`, p.ej. `text_ch1.tex` -> `text_ch1_sin_comentarios.tex`).

Reglas de limpieza:
  - Se elimina todo lo que va desde un `%` no escapado hasta el final de la línea.
  - Un `\%` (porcentaje escapado) NO es comentario y se conserva.
  - Las líneas que SOLO contienen un comentario (con o sin espacios delante) se
    eliminan por completo (no dejan línea en blanco espuria).

Uso:
    python3 tools/strip_comments.py            # procesa Chapter*/ y Appendix/
    python3 tools/strip_comments.py fichero.tex [...]   # ficheros concretos

Código de salida: 0 siempre que no haya errores de E/S.
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUFFIX = "_sin_comentarios"


def strip_line(line):
    """Devuelve la línea sin su comentario LaTeX, o None si era solo comentario.

    Un `%` inicia comentario salvo que vaya precedido por un número IMPAR de
    barras invertidas (`\\%` es un porcentaje literal; `\\\\%` sí es comentario).
    """
    # Conserva el salto de línea final para reinsertarlo intacto.
    newline = ""
    body = line
    if line.endswith("\r\n"):
        newline, body = "\r\n", line[:-2]
    elif line.endswith("\n"):
        newline, body = "\n", line[:-1]

    i = 0
    while i < len(body):
        if body[i] == "%":
            # Cuenta las barras invertidas inmediatamente anteriores.
            backslashes = 0
            j = i - 1
            while j >= 0 and body[j] == "\\":
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                # Comentario: corta aquí.
                code = body[:i]
                if code.strip() == "":
                    return None  # la línea era solo comentario -> se elimina
                return code.rstrip() + newline
        i += 1
    return body + newline


def strip_file(src):
    """Crea la copia sin comentarios de `src`. Devuelve la ruta de salida."""
    root, ext = os.path.splitext(src)
    dst = root + SUFFIX + ext
    with open(src, "r", encoding="utf-8") as f:
        lines = f.readlines()
    out = []
    for line in lines:
        stripped = strip_line(line)
        if stripped is not None:
            out.append(stripped)
    with open(dst, "w", encoding="utf-8") as f:
        f.writelines(out)
    return dst


def collect_tex():
    """Lista los .tex de Chapter*/ y Appendix/, excluyendo las copias generadas."""
    patterns = [
        os.path.join(ROOT, "Chapter*", "*.tex"),
        os.path.join(ROOT, "Appendix", "*.tex"),
    ]
    files = []
    for pat in patterns:
        for path in sorted(glob.glob(pat)):
            if os.path.splitext(path)[0].endswith(SUFFIX):
                continue  # no reprocesar copias ya generadas
            files.append(path)
    return files


def main(argv):
    args = argv[1:]
    if args:
        files = [os.path.abspath(p) for p in args]
    else:
        files = collect_tex()

    if not files:
        print("No se encontró ningún .tex que procesar.")
        return 0

    for src in files:
        try:
            dst = strip_file(src)
        except OSError as e:
            print(f"[error] {src}: {e}", file=sys.stderr)
            continue
        print(f"{os.path.relpath(src, ROOT)} -> {os.path.relpath(dst, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
