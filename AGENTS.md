<!-- INIT:START -->
# ⚙️ INICIALIZACIÓN (bloque temporal, se borra al terminar)

Si lees esto, la plantilla está **sin inicializar**. Hazlo antes de redactar nada:

1. **Pregunta al usuario, todo de una vez:**
   - tipo de trabajo (TFG, TFM o tesis), título, autor, titulación o programa, director(es), departamento o área y fecha;
   - idioma principal (por defecto, español);
   - tema en 2-3 frases, objetivos y capítulos previstos;
   - qué fuentes tiene ya (los PDF van en `papers/`);
   - si habrá presentación de defensa;
   - si quiere instalar los MCP y skills recomendados en `README.md` (son de terceros: instala solo los que acepte);
   - si quiere que los commits lleven un trailer de coautoría del agente.

   Lo que aún no sepa queda como `[PENDIENTE: ...]`. No te lo inventes.
2. **Sustituye los campos `{{CAMPO}}`.** Localízalos con:
   `grep -rnE '\{\{[A-Z]{3,}\}\}' --include='*.tex' --include='*.md' .`
3. **Adapta los capítulos** a lo acordado: carpetas `ChapterN/`, sus `\chapter`, `\label` y `\fancyhead`, los `\include` de `main.tex`, la sección 4 de este fichero y `TODO.md`.
4. **Si el idioma no es el español**, cambia: `main=` de `babel` y los títulos de los índices y la bibliografía en `main.tex`; "Capítulo"/"Apéndice" en los `\fancyhead`; `acronyms_symbols.tex`; `abstract/acknowledgements.tex`; `babel` en `Presentation/presentation.tex`; y las menciones al español de este fichero.
5. **Fuentes:** si ya hay PDF en `papers/`, añade su entrada a `bibliography.bib`, crea su ficha en `papers/KB/` (modelo: `_PLANTILLA.md`) y regístrala en `_INDEX.md`.
6. **Si no habrá presentación**, borra `Presentation/` y la sección 8.3.
7. **Prepara y comprueba el entorno:**
   ```bash
   python3 -m venv figuras/venv && figuras/venv/bin/pip install -r requirements.txt
   latexmk
   python3 tools/check_acronyms.py
   ```
   Si falta alguna herramienta (TeX Live, `latexmk`, Python), dile al usuario qué instalar.
8. **Renombra `LICENSE` a `LICENSE-PLANTILLA`**: la MIT cubre la plantilla, no el texto del trabajo. **Reemplaza `README.md`** por uno breve del trabajo (título, autor y cómo compilar). Si el usuario está de acuerdo, conserva la mención a la plantilla.
9. **Borra este bloque** y comprueba que el `grep` del paso 2 ya no devuelve nada:
   `perl -ni -e 'print unless /^<!-- INIT:START/../^<!-- INIT:END/' AGENTS.md`
10. Haz el commit `Inicializar plantilla` y resume al usuario lo configurado y lo que queda en `TODO.md`.
<!-- INIT:END -->
# AGENTS.md — Guía para redactar el trabajo

Documento de instrucciones para asistir en la **redacción del trabajo en LaTeX, en
{{IDIOMA}}**. Lee esto antes de escribir o editar cualquier `.tex`.

---

> ## ⛔ REGLA #0 — NO INVENTAR INFORMACIÓN RELEVANTE (la más importante)
> **Nunca te inventes** una afirmación técnica, cifra, ecuación, dato, resultado o cita de la que
> no estés **seguro**. Ante la duda, en este orden: (1) **léelo del PDF original**; (2) **búscalo
> en la web y añade la fuente** (o pide al usuario que la busque); (3) **pregunta al usuario**.
> Mejor un hueco `[PENDIENTE: ...]` que un dato fabricado.
>
> **Sí puedes** (y conviene, para que el texto fluya y se entienda): **parafrasear** los papers con
> tus palabras y **añadir conocimiento general bien establecido** (definiciones, contexto,
> fundamentos) cuando ayude a explicar, pero **busca y cita también una fuente** para ese
> conocimiento general. La línea roja es **no fabricar datos/cifras/resultados/ecuaciones específicos**
> sin respaldo. Si dudas de si algo cuenta como "información relevante", **pregunta al usuario**.

---

## 1. Qué es este proyecto
{{TIPO}} (Escola d'Enginyeria, UAB), {{TITULACION}}: **{{TITULO}}**.

{{TEMA}}

Idioma del documento principal: **{{IDIOMA}}** (opción `main=` de `babel`, ver `main.tex`).

## 2. Estructura de ficheros del repo
- `main.tex` — documento maestro (clase `book`, `twoside`, 11pt). NO reestructurar sin pedirlo.
- `frontpage.tex`, `abstract/{abstract,resum,resumen,acknowledgements}.tex` — front matter.
  - `abstract.tex` = inglés, `resum.tex` = catalán, `resumen.tex` = español. Los tres son resúmenes.
- `acronyms_symbols.tex` — **glosario de acrónimos y símbolos** (mantener actualizado, ver §6).
- `Chapter1/text_ch1.tex`, `Chapter2/text_ch2.tex`... — capítulos. `Appendix/` — apéndices.
- `bibliography.bib` — **fuentes**. Estilo `IEEEtran` (alternativa incluida: `tesi.bst`). Ver §5 y §7.
- `papers/` — los PDF fuente.
- `papers/KB/` — **base de conocimiento** (una ficha `.md` por paper + `_INDEX.md`).
  **SIEMPRE consulta la ficha KB del paper antes de redactar o citar algo de él.**
- `figuras/ChapterX/` — figuras y los scripts que las generan (§8.2).
- `Presentation/` — presentación de la defensa (§8.3).
- `tools/` — `check_acronyms.py` (verificador de acrónimos, §6) y `strip_comments.py` (copias de los
  `.tex` sin comentarios, con sufijo `_sin_comentarios`; no las edites, se regeneran).
- `TODO.md` — **lo que queda por redactar o hacer**. Consúltalo al empezar y actualízalo al terminar.
- `.output/` — salida de compilación (latexmk).

## 3. Flujo de trabajo para redactar (IMPORTANTE)
1. **Lee primero lo que YA está escrito** en el `.tex` del capítulo/sección (y, si hace
   falta, en los capítulos vecinos) **y `acronyms_symbols.tex`** (siglas ya definidas, §6):
   así continúas el hilo, no repites, no duplicas acrónimos y mantienes coherencia y notación.
2. **Abre `papers/KB/_INDEX.md`** para ver el mapa paper→capítulo y el estado.
3. Para el capítulo/sección que toque, **mira las fichas KB** de los papers asignados
   (columna "Cap. principal"). ⚠️ **Las fichas son solo un MAPA/índice**: te dicen *qué*
   paper, *qué* sección y *qué* página/ecuación/tabla mirar, y resumen ideas y cifras.
   **NO redactes copiando de la ficha.**
4. **Antes de escribir nada, ABRE EL PDF original** del paper (en `papers/`) y **lee las
   páginas concretas** que la ficha señala. **La fuente de verdad es el PDF, no el `.md`.**
   El texto, las cifras, las ecuaciones y las figuras se toman del PDF leído en el momento
   (la ficha solo te dice dónde mirar y puede tener erratas o aproximaciones).
5. **Redacta en {{IDIOMA}}**, citando cada afirmación con `\cite{key}` **+ comentario LaTeX
   de trazabilidad** (paper + página/ecuación/tabla; ver §5). Nada sin fuente del `.bib`.
6. Si falta un dato o una ecuación es dudosa, **NO la inventes** (Regla #0): (1) reléelo del
   PDF; (2) **búscalo en la web y añade la fuente**; (3) **pregunta al usuario**.
7. Añade los **acrónimos y símbolos** nuevos a `acronyms_symbols.tex` (§6).
8. Mantén la **coherencia entre fuentes**: respeta las decisiones ya documentadas en "Notas de
   coherencia" del índice. **Si detectas una incoherencia nueva** (entre papers, o con lo ya escrito
   en otros capítulos), **PREGUNTA AL USUARIO**; no la resuelvas por tu cuenta inventando una salida.
9. **Al terminar una sección, entrega un RESUMEN al usuario** de lo que debe repasar: qué se
   redactó, **fuentes citadas** (con su página/ecuación para comprobarlas), **figuras** generadas,
   **acrónimos** nuevos añadidos, y cualquier `[PENDIENTE: ...]` o duda abierta. Marca lo hecho en `TODO.md`.

## 3.1 Profundidad y alcance del texto (nivel paper)
- El texto debe tener **profundidad de paper**: explica **todo** el contenido relevante con el
  mismo detalle con que lo explican las fuentes, **sin saltarte nada**: modelos, hipótesis,
  derivaciones, parámetros, ecuaciones y resultados.
- **Excepción:** si el usuario indica en el prompt inicial qué partes redactar **a fondo** y cuáles
  **por encima** (o cuáles omitir), respeta esa guía. Si no dice nada, **por defecto ve a fondo**.

## 3.2 Control de versiones — COMMIT en local por cada cambio (IMPORTANTE)
Se trabaja sobre el **repositorio git local** (rama `main`). **Tras cada tarea o prompt que modifique
ficheros, haz un commit en local** con los cambios, para que el usuario pueda revisar fácilmente qué se ha tocado.
- **Commits temáticos y pequeños:** agrupa por cambio lógico (p.ej. "renombrar X", "redactar §Y"). Si
  un prompt hace dos cosas independientes, haz dos commits.
- **`git add` selectivo:** añade solo los ficheros que tú has tocado para esa tarea; no mezcles en tu
  commit cambios ajenos que hubiera sin guardar.
- **Mensaje claro en {{IDIOMA}}:** primera línea concisa (qué y dónde) y, si hace falta, un cuerpo con el
  porqué y los ficheros clave.
- **Trailer de coautoría del agente:** {{COAUTORIA}}.
- **Solo local:** NO hagas `push` ni crees ramas salvo que el usuario lo pida; quédate en `main`.
- **Commitea trabajo que compila:** hazlo **después** de compilar sin errores y de pasar
  `python3 tools/check_acronyms.py`.

## 4. Contenido y argumento de cada capítulo (qué contar y con qué fuente)
> Detalle fino en `papers/KB/_INDEX.md` (mapa paper→capítulo) y en cada ficha. Completa cada punto con
> el argumento concreto del trabajo y las keys de sus fuentes a medida que se decidan.

- **Ch1 Introducción.** Contexto y motivación, estado del arte, objetivos y metodología (incluido el
  hardware y software usado y el uso de la inteligencia artificial). [PENDIENTE: argumento y fuentes]
  - El párrafo de uso de IA está **comentado** en el `.tex`: es una declaración del autor. No lo descomentes
    hasta que el usuario confirme que describe lo que se ha hecho de verdad.
- **Ch2 Fundamentos teóricos.** Modelos, conceptos y notación que usa el resto del trabajo.
  [PENDIENTE: argumento y fuentes]
- **Ch3 Diseño de la solución.** Planteamiento, hipótesis, requisitos y método propuesto.
  [PENDIENTE: argumento y fuentes]
- **Ch4 Implementación.** Qué se ha construido, con qué herramientas y cómo se ha verificado.
  [PENDIENTE: argumento y fuentes]
- **Ch5 Resultados.** Montaje experimental, métricas, resultados y contraste con lo esperado.
  [PENDIENTE: argumento y fuentes]
- **Ch6 Conclusión.** Qué se logró respecto a cada objetivo y trabajo futuro.
  [PENDIENTE: argumento y fuentes]

## 5. Cómo citar (BibTeX keys)
Usa `\cite{key}`. Las keys están en `bibliography.bib`, una por ficha KB, con formato `AutorAño`
(p.ej. `Lamport1994`; si se repite, añade un sufijo que distinga: `Autor2025ML`, `Autor2025Timing`).
El mapeo key↔ficha está en el índice KB.

**Convención de cita con trazabilidad (OBLIGATORIA).** Junto a CADA `\cite{}` deja un
comentario LaTeX `%` indicando **qué se cita y de dónde exactamente** (página, ecuación,
tabla o figura), para que el usuario pueda **comprobarlo en el PDF**. El comentario `%` no
se imprime en el PDF compilado; sirve solo para auditar las fuentes. Ejemplos del formato:
```latex
Los parámetros del sistema se resumen en la Tabla~\ref{tab:param}~\cite{Autor2022}. % Autor2022, Tabla II, p.10
El error cuadrático medio baja a un valor de X~\cite{Autor2025}. % Autor2025, Abstract + Tabla III, p.711
\begin{equation}\label{eq:ejemplo}
  ...
\end{equation} % Autor2009, ec. (4.33), p.89
```
**Fuentes web → `.bib` (OBLIGATORIO).** Si usas una fuente web (te la dé el usuario o la busques tú),
añádela como **entrada nueva en `bibliography.bib`** (p.ej. `@misc`/`@online` con URL y fecha de
consulta) y cítala con `\cite{}` como cualquier paper, más su comentario `%` de trazabilidad. No
dejes URLs sueltas en el texto sin su entrada en el `.bib`.

**Herramientas de búsqueda web.** Para cumplir la Regla #0 (datos actuales con fuente), usa la búsqueda
web de tu agente o, si el usuario lo tiene configurado, el servidor MCP `MCP_DOCKER` (opcional: Docker MCP
Toolkit con un perfil `redactar` que incluya DuckDuckGo, Wikipedia y Fetch). Se arranca con
`docker mcp gateway run --profile redactar` (`docker.exe` desde WSL). Si tu agente carga las
herramientas bajo demanda, carga antes sus esquemas (en Claude Code, con `ToolSearch`:
`select:mcp__MCP_DOCKER__...`):
- `mcp__MCP_DOCKER__search`: búsqueda web (DuckDuckGo).
- `mcp__MCP_DOCKER__search_wikipedia`, `get_summary`, `get_article`, `get_sections`: buscar y leer
  artículos de Wikipedia (por defecto en inglés).
- `mcp__MCP_DOCKER__fetch`: descargar una URL como markdown. Respeta `robots.txt`: los artículos
  normales de Wikipedia se descargan, pero sus páginas `Special:` (incluida "Citar esta página") y
  la API `/w/` están **bloqueadas**.

**MCP y skills para fuentes y redacción (opcionales).** Si están instalados, úsalos así:
- Buscar fuentes: MCP `openalex` y `arxiv`, skill `paper-lookup`. Biblioteca del usuario: MCP `zotero`.
- Leer los PDF: skill `pdf`. Comprobar metadatos y BibTeX: `citation-management`.
- Redactar: `scientific-writing`. Revisar un capítulo terminado: `peer-review`. Figuras: `scientific-visualization`.
- **Las reglas de este fichero mandan** sobre las de cualquier skill (idioma, estilo, citas y trazabilidad).
- Un resultado de búsqueda o un *abstract* **no es una fuente leída**: consigue el PDF, guárdalo en `papers/`,
  crea su ficha y léelo antes de citarlo. No instales nada sin permiso del usuario.

**Citar un artículo de Wikipedia.** La página oficial "Citar esta página" (la del BibTeX) está
bloqueada por `robots.txt`, así que **construye tú la entrada `@misc`** con el formato de Wikipedia
y añádela al `.bib`:
```bibtex
@misc{eswiki:Titulo,
  author       = {{Wikipedia}},
  title        = {T\'itulo --- {W}ikipedia, La enciclopedia libre},
  year         = {AAAA},
  howpublished = {\url{https://es.wikipedia.org/wiki/Titulo}},
  note         = {[Internet; consultado el DD de mes de AAAA]}
}
```
Para fijar una revisión concreta (recomendable, reproducible), añade `&oldid=NNN` a la URL; el
`oldid` se copia de "Enlace permanente"/"Citar esta página" en el navegador.

## 6. Acrónimos y símbolos (`acronyms_symbols.tex`)
- **Lee primero `acronyms_symbols.tex`** para saber qué acrónimos ya existen y **no
  duplicarlos** ni redefinirlos.
- **Primera aparición = forma larga + sigla entre paréntesis**, y solo a partir de ahí se
  usa la sigla suelta. Ej.: "...el formato de documento portátil (PDF)..."; después, "PDF" a secas.
  (La forma larga inglesa va en `\textit{}`, ver §8.1.)
- Cada vez que introduzcas un acrónimo o símbolo nuevo en el texto, **añádelo** a la tabla
  correspondiente de `acronyms_symbols.tex` (formato `longtable` ya presente).
- **VERIFICA con el script** tras redactar: `python3 tools/check_acronyms.py` (escanea
  `Chapter*/text_ch*.tex` en orden) o sobre un fichero concreto, p.ej.
  `python3 tools/check_acronyms.py Chapter2/text_ch2.tex`. Lee las siglas dinámicamente del
  glosario y avisa de: sigla usada **antes** de definirse, usada **sin** definir, definida
  **2 veces**, en el texto pero **no en el glosario**, o en el glosario pero **sin usar**.
  Sale con código 1 si hay errores. (Fixtures de prueba en `tools/_test_acronimos_{bien,mal}.tex`.)
- Define cada símbolo con su significado y mantén la notación **consistente** en todo el trabajo
  (cuidado: distintos papers usan símbolos distintos para lo mismo; unifica).

## 7. Estado de `bibliography.bib`
Mantenlo saneado: sin claves vacías ni duplicadas, con título, autores y año comprobados contra el PDF.
Si encuentras un problema, corrígelo y anótalo en `papers/KB/_INDEX.md` (sección "Problemas de
`bibliography.bib`").

## 8. Convenciones LaTeX (de `main.tex`, respétalas)
- Clase `book`, `\documentclass[a4paper,11pt,twoside,openright,final]{book}`. `inputenc utf8`.
- `babel` con `main=spanish` (también carga `english` y `catalan`). Usa `\begin{otherlanguage}{english}`
  para el texto en otro idioma (ver `abstract/abstract.tex`).
- Comandos propios definidos en `main.tex`: `\v{}` (negrita vector), `\eq{}`, `\p{}` (paréntesis
  grande), `\corch{}` (corchetes), `\llav{}` (llaves). `amsmath`/`amssymb`/`amsthm` cargados.
- Cabeceras `fancyhdr` ya configuradas por capítulo (no tocar los `\fancyhead` salvo en capítulos nuevos).
- **Compilación:** `latexmk` (hay `.latexmkrc`). Salida en `.output/`. Tras editar, compila para
  comprobar que no rompes nada (`latexmk` desde la raíz). Bibliografía con `bibtex` (estilo `IEEEtran`).
- **Ante un error** (de compilación u otro): consulta primero el **Registro de errores** al final de
  este documento (§10). Si está, aplica la solución; si no, resuélvelo y **añade allí una entrada nueva**.
- Ecuaciones: usa `equation`/`align` de `amsmath`. Numera las que se citen. Define todo símbolo
  la primera vez. Mantén coherencia con `acronyms_symbols.tex`.

## 8.1 Tipografía y estilo (IMPORTANTE)
- **Casi nunca uses `\textbf`.** Resérvalo para lo imprescindible (p.ej. una entrada de
  glosario). **NO uses negrita para dar énfasis a palabras importantes** dentro del texto.
- **Anglicismos en `\textit`.** Las palabras técnicas en inglés que se dejan sin traducir van
  en cursiva: `\textit{frame}`, `\textit{payload}`, `\textit{downlink}`, etc. (define el término
  la 1ª vez si hace falta).
- Énfasis legítimo y puntual: `\emph{}` (cursiva), no negrita.
- **Cada párrafo en UNA sola línea** del `.tex`, sin saltos de línea internos que partan el párrafo;
  separa los párrafos con una línea en blanco.
- **No uses la raya `---`** (em-dash) en la prosa del trabajo: sustitúyela por comas, paréntesis o dos
  puntos. El guion corto `--` (en-dash) solo para rangos numéricos (`10,7--12,7~GHz`).
- **Evita las autorreferencias.** Reduce al mínimo imprescindible las menciones tipo "en este Trabajo
  de Fin de Grado" o "en este trabajo", y los giros como "en esta sección..." o "en el presente
  capítulo...". Redacta de forma directa e impersonal (solo cuando aporten claridad de verdad).

## 8.2 Figuras (generadas en Python)
- Hay un **venv** en `figuras/venv`. Si falta, créalo con
  `python3 -m venv figuras/venv && figuras/venv/bin/pip install -r requirements.txt`.
- **Genera las figuras con scripts de Python** y **guarda el script** (historial reproducible)
  en `figuras/`. Organiza por capítulo en **subcarpetas**: el código y la imagen de salida de
  una figura del Ch2 van en `figuras/Chapter2/` (Ch3 → `figuras/Chapter3/`, etc.).
- Configura las figuras para que usen **la misma familia tipográfica, tamaño y estilo de letra
  que el documento LaTeX**; cuando sea posible, usa el renderizado de texto de LaTeX para
  mantener la coincidencia exacta.
- Exporta **siempre a PDF vectorial** en esa misma subcarpeta para conservar la calidad al ampliarlas.
- Inclúyelas en el `.tex` con `graphicx` y la ruta desde la raíz (p.ej.
  `\includegraphics{figuras/Chapter2/nombre.pdf}`), con `\caption` y `\label`, y **cita la fuente** si la
  figura reproduce/adapta datos de un paper.
- **Pies de figura BREVES.** El `\caption` debe ser **una sola frase** que diga qué muestra la figura;
  el detalle (qué es cada panel, las cifras concretas, la interpretación, la fuente) va en el **texto** del
  capítulo y en los **comentarios `%`**, no en el pie. Usa el argumento corto `\caption[lista]{pie}` para
  el índice de figuras. Nada de pies de varias frases que repitan lo ya dicho en el cuerpo.
- Ejecuta el script con `figuras/venv/bin/python figuras/ChapterX/script.py`. Mantén un
  nombre claro script↔imagen para poder regenerarla.
- **¿Cuántas figuras por sección?** Guíate por los **papers fuente**: dónde ilustran las
  explicaciones con figuras, qué representan y con qué frecuencia las usan; replica ese criterio.
  Si el usuario pide figuras explícitamente, hazlas. **Además**, añade por iniciativa propia las
  que creas que ayudan: si un concepto se entiende **mejor con una imagen que sin ella**, ponla.

## 8.3 Presentación (`Presentation/`)
- `presentation.tex` (Beamer 16:9) trae los bloques de diseño: `card`, `acard`, `\bignum`, `\iconcirc`,
  `\kw`, `\am` y `\divider`. Se compila con `latexmk presentation.tex` **desde `Presentation/`**.
- Puede usar las figuras del trabajo con su ruta desde la raíz (`figuras/ChapterX/...`); las propias van en
  `Presentation/figs/`.
- `guion.md` es el guion del orador: una cabecera `## N — Título` por diapositiva, con la misma numeración.
- Para pasarla a PowerPoint con notas, desde `Presentation/`:
  ```bash
  ../figuras/venv/bin/python pdf_to_pptx.py .output/presentation.pdf -o presentacion.pptx
  ../figuras/venv/bin/python notes_to_pptx.py presentacion.pptx guion.md
  ```
  `pdf_to_pptx.py` genera diapositivas vectoriales (necesita `poppler-utils`); `pdf_to_pptx2.py`, en imagen.

## 9. Reglas de oro para la redacción
- **⛔ NO INVENTAR información relevante (Regla #0).** No fabriques datos/cifras/resultados/ecuaciones
  sin respaldo: relee el PDF, busca en la web (con fuente) o **pregunta**. **Sí** puedes parafrasear
  y añadir conocimiento general (con fuente). Prefiere un `[PENDIENTE: ...]` a un dato inventado.
- **Profundidad de paper (§3.1):** explica TODO con el detalle de la fuente, sin saltarte nada, salvo
  que el usuario indique qué partes a fondo y cuáles por encima.
- **Leer del PDF, no de la ficha.** La ficha KB es solo el mapa (qué paper y dónde mirar); el
  contenido que se redacta y se cita se toma **del PDF original leído en el momento**.
- **Toda afirmación técnica → citada** con una fuente del `.bib`, **con comentario `%` de
  trazabilidad** (paper + página/ecuación/tabla/figura) al lado de cada `\cite{}` (§5). Nada sin fuente.
- **Cifras exactas** desde las tablas de los papers (no de curvas/figuras rasterizadas, marcadas
  como aproximadas en las fichas).
- **Ecuaciones dudosas** (marcadas en el índice) → reléelas del PDF o pídeselas al usuario; no inventarlas.
- **Si falta un dato:** búscalo en la web y **añade la fuente** (al `.bib` y/o en el comentario `%`),
  o pide al usuario que lo busque. Nunca lo rellenes a ojo.
- **Coherencia:** respeta las "Notas de coherencia" ya resueltas del índice; ante una **incoherencia
  nueva** (entre fuentes o con lo ya escrito), **PREGUNTA AL USUARIO**.
- **Al acabar una sección:** entrega un **resumen al usuario** (texto redactado, fuentes con
  página/ecuación, figuras, acrónimos nuevos, `[PENDIENTE]`s) para que lo repase (§3, paso 9).
- **Lee lo ya escrito** en el `.tex` antes de continuar (no repetir, mantener hilo y notación).
- **Estilo (§8.1):** casi nunca `\textbf` (nunca para énfasis); anglicismos en `\textit`; énfasis
  puntual con `\emph{}`.
- **Figuras (§8.2):** genéralas con Python en `figuras/ChapterX/` (venv `figuras/venv`), guarda el script.
- **Acrónimos (§6):** 1ª vez = forma larga + (SIGLA); no dupliques; tras redactar corre
  `python3 tools/check_acronyms.py` y añade las siglas nuevas a `acronyms_symbols.tex`.
- **Formato del texto (§8.1):** un párrafo = una línea; nada de `---`; evita autorreferencias
  ("en este trabajo", "en esta sección").
- **Fuentes web → `.bib` (§5):** toda fuente web (dada o buscada) se añade a `bibliography.bib` y se cita.
- **Errores (§10):** ante un error, mira primero el Registro de errores (al final); añade allí los que resuelvas.
- **Git (§3.2):** tras cada cambio, haz un commit en local (rama `main`, sin push) con mensaje claro.
- Tono: trabajo de ingeniería, técnico pero claro. Lenguaje neutro. Define acrónimos en su 1ª aparición.
- No reestructures `main.tex` ni el front matter sin que el usuario lo pida.

## 10. Registro de errores y soluciones (CONSULTAR ante un error)
> Flujo: ante un error (compilación LaTeX, verificador de acrónimos, etc.) **busca primero aquí**.
> Si está, aplica la solución conocida. Si no está, resuélvelo y **añade una entrada nueva al final
> de esta lista** (síntoma → causa → solución), para no repetir el diagnóstico en el futuro.

1. **Figuras PDF no se incluyen / "Unknown graphics extension: .pdf" o "File not found".**
   - *Síntoma:* al añadir `\includegraphics{...pdf}` falla la inclusión o no aparece la figura.
   - *Causa:* `graphicx` cargado con `[dvips]`, pero el proyecto compila con **pdflatex**
     (`$pdf_mode = 1` en `.latexmkrc`). El driver `dvips` espera EPS y no reconoce `.pdf`.
   - *Solución:* cargar `graphicx` **sin** opción de driver (`\usepackage{graphicx}`) para que
     autodetecte `pdftex`, que admite PDF/PNG/JPG de forma nativa. (Ya está así en `main.tex`.)

2. **`latexmk` aborta con "LaTeX didn't generate the expected log file '.output/main.log'" (WSL2).**
   - *Síntoma:* `latexmk` escribe el PDF (`Output written on .output/main.pdf`) pero luego dice que
     no encuentra el `.log` y corta tras **una sola pasada**, dejando `\ref`/`\cite` sin resolver
     (aparecen "??").
   - *Causa:* condición de carrera del sistema de ficheros de WSL2: el `.log` sí se generó, pero el
     `stat()` de `latexmk` no lo ve a tiempo.
   - *Solución:* el PDF de cada pasada es válido. Para converger las referencias cruzadas, lanzar
     `pdflatex` directamente las pasadas que falten (1-2), apuntando `TEXINPUTS` a `.output` para que
     encuentre el `.bbl`:
     `TEXINPUTS=".output:$TEXINPUTS" pdflatex -output-directory=.output -interaction=nonstopmode -file-line-error main.tex`
     Repetir hasta que no haya aviso "Rerun to get cross-references right".

3. **`Incompatible glue units. \es@sppercent ...` al escribir un porcentaje.**
   - *Síntoma:* error de compilación en una línea con un `%` (p.ej. `$61{,}8\,\%$`).
   - *Causa:* `babel` con `main=spanish` hace de `%` un carácter activo (`\es@sppercent`).
     Dentro de modo matemático, `\,\%` choca con ese atajo y produce "Incompatible glue units".
   - *Solución:* escribir el porcentaje en **modo texto**, no dentro de `$...$`. Usa el número
     en texto con coma decimal y el signo con espacio fino: `61,8\,\%`, `0,66\,\%` (no `$61{,}8\,\%$`).

4. **El verificador `check_acronyms.py` marca una clave de cita/etiqueta como sigla.**
   - *Síntoma:* aviso `[no en glosario] 'XX1234' parece una sigla...` por un `\cite{XX1234}`
     (o un `\ref{...}`/`\label{...}` con texto en mayúsculas).
   - *Causa:* `to_plain()` quitaba el nombre del comando pero conservaba el contenido de `{..}`,
     de modo que la clave quedaba como texto analizable.
   - *Solución:* `to_plain()` elimina ya `\cite/\ref/\eqref/\pageref/\label/\includegraphics/...`
     junto con su argumento `{..}`. Si pasa con otro comando, añádelo a esa lista en `tools/check_acronyms.py`.

5. **`pdflatex -output-directory=.output` vacía el `.bbl` y las citas salen "undefined" (WSL2).**
   - *Síntoma:* tras `bibtex` el `.output/main.bbl` tiene contenido, pero una pasada de
     `pdflatex -output-directory=.output` lo deja en **0 bytes**; las pasadas siguientes dan decenas de
     `Citation ... undefined` y `latexmk` aborta (exit 12, "Latex failed to resolve N citations"). El
     número de páginas oscila entre pasadas. Es una variante del error 2 (carrera del sistema de ficheros WSL2).
   - *Causa:* condición de carrera entre el `\@input{main.bbl}` que dispara `\bibliography` y la escritura
     en el `aux_dir`: una pasada de `pdflatex` puede truncar el `.bbl` a 0 **aunque esa misma pasada lo
     haya leído** (esa pasada sí resuelve las citas; la siguiente, con el `.bbl` ya vacío, ya no).
   - *Solución:* no fiarse de una sola pasada. Repetir el ciclo `{bibtex; pdflatex}` (con `bibtex` ejecutado
     **dentro** de `.output`, `BIBINPUTS=".:..:" BSTINPUTS=".:..:"`) hasta que una pasada dé a la vez
     **0 `undefined` y 0 "Rerun to get cross-references right"**; el PDF de esa pasada es el bueno (no correr
     más `pdflatex` después, que volvería a vaciar el `.bbl`):
     ```bash
     for i in 1 2 3 4; do
       ( cd .output && BIBINPUTS=".:..:" BSTINPUTS=".:..:" bibtex main >/dev/null 2>&1 )
       TEXINPUTS=".output:$TEXINPUTS" pdflatex -output-directory=.output -interaction=nonstopmode -file-line-error main.tex >/tmp/p$i.log 2>&1
       grep -cE 'Citation .* undefined|Reference .* undefined' /tmp/p$i.log   # parar cuando =0 y sin "Rerun to get"
     done
     ```

6. **`latexmk` falla porque BibTeX dice "I found no \citation commands".**
   - *Síntoma:* el PDF se genera, pero `latexmk` termina con error de BibTeX.
   - *Causa:* no queda ninguna `\cite{}` en todo el documento (típico al borrar la sección de ejemplo).
   - *Solución:* mantener la sección "Ejemplo de formato" del Ch2 hasta que exista la primera cita real.
