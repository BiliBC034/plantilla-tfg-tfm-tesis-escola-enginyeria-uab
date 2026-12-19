#!/usr/bin/env python3
"""
Figura de ejemplo (Capítulo 2): oscilación amortiguada y su envolvente.

Genera ejemplo.pdf (vectorial) en esta misma carpeta.
Ejecutar:  figuras/venv/bin/python figuras/Chapter2/ejemplo.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.linewidth": 0.8,
    "mathtext.fontset": "cm",
})

A, F0, TAU = 1.0, 5.0, 0.5  # amplitud, frecuencia (Hz), constante de tiempo (s)


def main():
    t = np.linspace(0, 2, 2000)
    env = A * np.exp(-t / TAU)
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(t, env * np.cos(2 * np.pi * F0 * t), color="#1f4e79", lw=1.3, label="$x(t)$")
    ax.plot(t, env, "--", color="0.45", lw=1.0, label="Envolvente")
    ax.plot(t, -env, "--", color="0.45", lw=1.0)
    ax.set_xlabel("Tiempo (s)")
    ax.set_ylabel("Amplitud")
    ax.set_xlim(0, 2)
    ax.grid(alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "ejemplo.pdf"))


if __name__ == "__main__":
    main()
