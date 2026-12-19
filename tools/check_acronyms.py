#!/usr/bin/env python3
"""
check_acronyms.py — Verificador de acrónimos del trabajo.

Lee las siglas DINÁMICAMENTE de `acronyms_symbols.tex` (sección "Lista de
acrónimos", entradas `\\textbf{SIGLA} & \\textit{Forma larga} ...`) y revisa uno o
varios ficheros de texto/LaTeX para comprobar que:

  1. Cada acrónimo se INTRODUCE la primera vez con su forma larga + la sigla entre
     paréntesis, p.ej. "órbita terrestre baja (LEO)", ANTES de usarlo suelto.
  2. No se usa un acrónimo del glosario sin haberlo definido en el texto.
  3. No se "redefine" (se expande con paréntesis) más de una vez.
  4. (Aviso) Acrónimos del glosario que no se usan en el texto.
  5. (Aviso) Siglas en mayúsculas usadas en el texto que NO están en el glosario
     (candidatas a añadir a `acronyms_symbols.tex`).

Uso:
    python3 tools/check_acronyms.py [fichero1.tex fichero2.tex ...]
Sin argumentos, escanea en orden Chapter1/text_ch1.tex, Chapter2/text_ch2.tex, ...
(ignora las copias `_sin_comentarios` de strip_comments.py).

Código de salida: 0 si no hay ERRORES (puede haber avisos), 1 si hay errores.
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSSARY = os.path.join(ROOT, "acronyms_symbols.tex")


def strip_comments(text: str) -> str:
    """Quita comentarios LaTeX (% hasta fin de línea), respetando \\%."""
    out = []
    for line in text.splitlines():
        m = re.search(r"(?<!\\)%", line)
        out.append(line[: m.start()] if m else line)
    return "\n".join(out)


def to_plain(text: str) -> str:
    """Texto plano para analizar: sin comentarios, sin comandos LaTeX ni sus
    argumentos opcionales `[..]`, y sin llaves. Preserva el orden de las palabras
    (evita falsos positivos tipo `\\fancyhead[RE]`, `\\label{...}`)."""
    text = strip_comments(text)
    # comandos cuyo argumento {..} es una CLAVE o RUTA (no prosa): se quitan junto
    # con su argumento (evita que claves de cita/etiqueta tipo \cite{TS38211} o
    # \ref{fig:...} se confundan con siglas).
    text = re.sub(
        r"\\(?:cite[a-zA-Z]*|ref|eqref|pageref|autoref|nameref|label|"
        r"includegraphics|input|include|bibliographystyle|bibliography)\*?"
        r"\s*(?:\[[^\]\n]*\])?\s*\{[^{}]*\}",
        " ", text)
    # \comando[opcional]  ->  fuera (incluye el nombre y el argumento [..])
    text = re.sub(r"\\[A-Za-z@]+\*?\s*\[[^\]\n]*\]", " ", text)
    # \comando suelto     ->  fuera (conserva el contenido de sus {..})
    text = re.sub(r"\\[A-Za-z@]+\*?", " ", text)
    # llaves de agrupación
    text = text.replace("{", " ").replace("}", " ")
    return text


def load_glossary(path: str) -> dict:
    """Devuelve {SIGLA: forma_larga} de la sección 'Lista de acrónimos'."""
    with open(path, encoding="utf-8") as f:
        tex = f.read()
    # Acotar a la sección de acrónimos (hasta 'Lista de símbolos' o fin).
    start = re.search(r"Lista de acr[oó]nimos", tex)
    s = start.end() if start else 0
    end = re.search(r"Lista de s[ií]mbolos", tex)
    e = end.start() if end else len(tex)
    section = tex[s:e]
    acros = {}
    for m in re.finditer(r"\\textbf\{([^}]+)\}\s*&\s*(?:\\textit\{([^}]+)\})?([^\\\n]*)", section):
        sigla = m.group(1).strip()
        larga = (m.group(2) or "").strip()
        acros[sigla] = larga
    return acros


def positions(token: str, text: str):
    """Posiciones (inicio) del token como palabra completa."""
    return [m.start() for m in re.finditer(r"(?<![\w/])" + re.escape(token) + r"(?![\w/])", text)]


def def_positions(token: str, text: str):
    """Posiciones del token cuando aparece DENTRO de un paréntesis (definición):
    acepta tanto '(LEO)' como 'órbita terrestre baja (Low Earth Orbit, LEO)'."""
    res = []
    for m in re.finditer(r"\(([^()]*)\)", text):
        for mm in re.finditer(r"(?<![\w/])" + re.escape(token) + r"(?![\w/])", m.group(1)):
            res.append(m.start(1) + mm.start())
    return res


def main(argv):
    if not os.path.exists(GLOSSARY):
        print(f"ERROR: no encuentro {GLOSSARY}")
        return 2
    acros = load_glossary(GLOSSARY)
    if not acros:
        print("AVISO: no se han encontrado acrónimos en acronyms_symbols.tex")

    files = argv[1:]
    if not files:
        files = glob.glob(os.path.join(ROOT, "Chapter*", "text_ch*.tex"))
        files = [f for f in files if re.search(r"text_ch\d+\.tex$", f)]
        # Orden numérico, para que Chapter10 vaya después de Chapter9.
        files.sort(key=lambda f: int(re.search(r"text_ch(\d+)\.tex$", f).group(1)))
    files = [f for f in files if os.path.exists(f)]
    if not files:
        print("ERROR: no hay ficheros que analizar.")
        return 2

    # Concatenar en orden para que la "primera vez" sea a nivel de documento.
    chunks = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            chunks.append(to_plain(fh.read()))
    text = "\n".join(chunks)

    errors, warnings = [], []

    # 1-4: chequeos sobre acrónimos del glosario.
    for sigla in sorted(acros):
        uses = positions(sigla, text)
        if not uses:
            warnings.append(f"[no usado] '{sigla}' está en el glosario pero no aparece en el texto.")
            continue
        defs = def_positions(sigla, text)
        bare = [p for p in uses if p not in set(defs)]
        if not defs:
            errors.append(f"[sin definir] '{sigla}' se usa pero nunca se introduce con su forma larga y la sigla entre paréntesis.")
        else:
            first_def = min(defs)
            if bare and min(bare) < first_def:
                errors.append(f"[uso antes de definir] '{sigla}' se usa suelto antes de su definición entre paréntesis.")
            if len(defs) > 1:
                warnings.append(f"[en paréntesis {len(defs)}x] '{sigla}' aparece entre paréntesis más de una vez (¿redefinición innecesaria?).")

    # 5: candidatas en mayúsculas no presentes en el glosario.
    candidates = {}
    for m in re.finditer(r"(?<![\w/])([A-Z][A-Z0-9]{1,}(?:/[A-Z0-9]+)*)(?![\w/])", text):
        tok = m.group(1)
        if tok not in acros:
            candidates[tok] = candidates.get(tok, 0) + 1
    IGNORE = {"OK", "II", "III", "IV", "IQ", "TFG", "TFM", "UAB", "PENDIENTE"}
    for tok, n in sorted(candidates.items()):
        if tok in IGNORE:
            continue
        warnings.append(f"[no en glosario] '{tok}' (x{n}) parece una sigla y no está en acronyms_symbols.tex.")

    print(f"Glosario: {len(acros)} acrónimos -> {', '.join(sorted(acros)) or '(ninguno)'}")
    print(f"Ficheros analizados: {len(files)}")
    print()
    if errors:
        print("ERRORES:")
        for e in errors:
            print("  ✗ " + e)
    if warnings:
        print("AVISOS:")
        for w in warnings:
            print("  • " + w)
    if not errors and not warnings:
        print("✓ Todo correcto: acrónimos bien introducidos y sin siglas sin definir.")
    elif not errors:
        print("\n✓ Sin errores (solo avisos).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
