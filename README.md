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
| `main.tex`, `Chapter1`–`6`, `Appendix` | Documento completo: portada UAB, resúmenes, índices y glosario |
| `AGENTS.md` | Las reglas de redacción que sigue el agente |
| `TODO.md` | Lo que te queda por redactar y hacer |
| `papers/` | Tus fuentes y una ficha de cada una |
| `figuras/` | Figuras con el script de Python que las genera |
| `tools/` | Verificador de acrónimos y limpiador de comentarios |
| `Presentation/` | Diapositivas de la defensa, guion y paso a PowerPoint |

## ¿Te ha servido?

Se agradece mucho una **mención a la plantilla** en tu trabajo y que la **compartas** con quien esté empezando el suyo. Una ⭐ también ayuda.

> Plantilla de redacción: https://github.com/BiliBC034/plantilla-tfg-tfm-tesis-escola-enginyeria-uab

<sub>Plantilla no oficial, hecha por un estudiante. Comprueba la normativa de tu titulación antes de entregar.</sub>
