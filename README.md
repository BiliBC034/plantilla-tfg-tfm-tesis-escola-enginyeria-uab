# Plantilla TFG / TFM / Tesis · Escola d'Enginyeria UAB

Plantilla LaTeX lista para redactar tu trabajo con un agente de IA (Claude Code, Codex, Cursor...), con reglas para que cite cada fuente y no invente datos. También funciona sin IA.

## Cómo se usa

1. Pulsa **Use this template** y clona tu nuevo repositorio.
2. Ábrelo en VS Code y acepta las extensiones recomendadas.
3. Escribe a tu agente: **«Inicializa la plantilla»**. Te pedirá los datos del trabajo y lo dejará todo configurado.

El PDF se genera al guardar (o con `latexmk`) en `.output/main.pdf`. **¿Sin IA?** Rellena `frontpage.tex` y escribe en las carpetas `Chapter`.

**Necesitas** TeX Live y Python 3. En Ubuntu o WSL:

```bash
sudo apt install texlive-full python3-venv poppler-utils
```

## Qué incluye

| | |
|---|---|
| `main.tex`, `Chapter1`–`6`, `Appendix` | Documento completo: portada UAB, resúmenes, índices, glosario y apartado de uso de IA |
| `AGENTS.md` | Las reglas de redacción que sigue el agente |
| `TODO.md` | Lo que te queda por redactar y hacer |
| `papers/` | Tus fuentes y una ficha de cada una |
| `figuras/` | Figuras con el script de Python que las genera |
| `tools/` | Verificador de acrónimos y limpiador de comentarios |
| `Presentation/` | Diapositivas de la defensa, guion y paso a PowerPoint |

## Skills y MCP recomendados

Opcionales. Ayudan a encontrar fuentes y a redactar:

| | Para qué |
|---|---|
| MCP [Zotero](https://github.com/54yyyu/zotero-mcp) | Consultar tu biblioteca de Zotero |
| MCP [OpenAlex](https://github.com/ourresearch/openalex-mcp-server) | Buscar papers, autores y citas (pide una cuenta gratuita) |
| MCP [arXiv](https://github.com/blazickjp/arxiv-mcp-server) | Buscar y leer papers de arXiv |
| Skills de [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills) | Buscar papers, comprobar el BibTeX, redactar, revisar y hacer figuras |
| Skill [pdf](https://github.com/anthropics/skills) de Anthropic | Extraer texto y tablas de los PDF |

<details>
<summary>Cómo instalarlos</summary>

Los MCP, en Claude Code (Zotero y arXiv necesitan [uv](https://docs.astral.sh/uv/getting-started/installation/)):

```bash
claude mcp add --scope user --transport http openalex https://mcp.openalex.org/mcp
claude mcp add --scope user arxiv -- uvx arxiv-mcp-server
uv tool install zotero-mcp-server
claude mcp add --scope user zotero -e ZOTERO_LOCAL=true -- zotero-mcp
```

En Zotero, activa *Settings → Advanced → Allow other applications on this computer to communicate with Zotero*.

Las skills, en cualquier agente compatible (necesitan Node.js):

```bash
npx skills add K-Dense-AI/scientific-agent-skills -g --skill paper-lookup --skill citation-management --skill scientific-writing --skill peer-review --skill scientific-visualization
npx skills add anthropics/skills -g --skill pdf
```

Son proyectos de terceros: revísalos antes de instalarlos.

</details>

## ¿Te ha servido?

Se agradece mucho una **mención a la plantilla** en tu trabajo y que la **compartas** con quien esté empezando el suyo. Una ⭐ también ayuda.

> Plantilla de redacción: https://github.com/BiliBC034/plantilla-tfg-tfm-tesis-escola-enginyeria-uab

## Licencia

[MIT](LICENSE) para la plantilla; lo que escribas con ella es tuyo. `tesi.bst` conserva su propia licencia y el logotipo pertenece a la UAB.

<sub>Plantilla no oficial, hecha por un estudiante. Comprueba la normativa de tu titulación antes de entregar.</sub>
