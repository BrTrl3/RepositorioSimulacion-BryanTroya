"""Vista grafica de la practica 8."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from model.transformada import acumulada_exponencial, densidad_exponencial

AZUL = "#2a78d6"
NARANJA = "#eb6834"
VERDE = "#1f9e6e"
COLORES = (AZUL, NARANJA, VERDE, "#8a5cc2", "#c2477a")
TEXTO = "#0b0b0b"
TEXTO_SECUNDARIO = "#52514e"
REJILLA = "#e4e3df"
FONDO = "#fcfcfb"

plt.rcParams.update(
    {
        "figure.facecolor": FONDO,
        "axes.facecolor": FONDO,
        "axes.edgecolor": REJILLA,
        "axes.labelcolor": TEXTO_SECUNDARIO,
        "axes.titlecolor": TEXTO,
        "axes.titlesize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": REJILLA,
        "grid.linewidth": 0.8,
        "xtick.color": TEXTO_SECUNDARIO,
        "ytick.color": TEXTO_SECUNDARIO,
        "legend.frameon": False,
        "lines.linewidth": 2,
    }
)


def _guardar(figura: Any, ruta: Path) -> Path:
    figura.tight_layout()
    figura.savefig(ruta, dpi=150)
    plt.close(figura)
    return ruta


def graficar_uniformes(datos: dict[str, Any], ruta: Path) -> Path:
    estadisticas = datos["estadisticas_uniforme"]
    figura, eje = plt.subplots(figsize=(8, 4.5))
    eje.hist(
        datos["uniformes"],
        bins=20,
        range=(0, 1),
        density=True,
        color=AZUL,
        edgecolor=FONDO,
        label="Muestra U",
    )
    eje.axhline(1.0, color=NARANJA, label="f(u) = 1 teorica")
    eje.set_title(
        f"Histograma de U(0,1): media = {estadisticas['media']:.4f}, "
        f"varianza = {estadisticas['varianza']:.4f}"
    )
    eje.set_xlabel("u")
    eje.set_ylabel("Densidad")
    eje.set_xlim(0, 1)
    eje.set_ylim(0, 1.35)
    eje.grid(axis="x", visible=False)
    eje.legend(loc="upper right", ncols=2)
    return _guardar(figura, ruta)


def graficar_exponencial(datos: dict[str, Any], ruta: Path) -> Path:
    tasa = datos["lambda"]
    muestra = datos["exponenciales"]
    limite = float(np.quantile(muestra, 0.995))
    x = np.linspace(0, limite, 400)

    figura, (izquierda, derecha) = plt.subplots(1, 2, figsize=(11, 4.5))
    izquierda.hist(
        muestra,
        bins=50,
        range=(0, limite),
        density=True,
        color=AZUL,
        edgecolor=FONDO,
        label="Histograma de X",
    )
    izquierda.plot(x, densidad_exponencial(x, tasa), color=NARANJA, label="f(x) teorica")
    izquierda.set_title(f"Densidad exponencial, lambda = {tasa}")
    izquierda.set_xlabel("x")
    izquierda.set_ylabel("Densidad")
    izquierda.grid(axis="x", visible=False)
    izquierda.legend(loc="upper right")

    ordenados = np.sort(muestra)
    empirica = np.arange(1, len(ordenados) + 1) / len(ordenados)
    derecha.plot(x, acumulada_exponencial(x, tasa), color=NARANJA, label="F(x) teorica")
    derecha.step(ordenados, empirica, where="post", color=AZUL, linewidth=1.2, label="Fn(x) empirica")
    derecha.set_xlim(0, limite)
    derecha.set_title("Distribucion acumulada")
    derecha.set_xlabel("x")
    derecha.set_ylabel("Probabilidad acumulada")
    derecha.legend(loc="lower right")
    return _guardar(figura, ruta)


def graficar_lambdas(datos: dict[str, Any], ruta: Path) -> Path:
    muestras = datos["muestras"]
    limite = float(np.quantile(muestras[min(muestras)], 0.99))
    x = np.linspace(0, limite, 400)

    figura, eje = plt.subplots(figsize=(9, 5))
    for color, (tasa, muestra) in zip(COLORES, muestras.items()):
        eje.hist(
            muestra,
            bins=60,
            range=(0, limite),
            density=True,
            histtype="step",
            color=color,
            linewidth=1.2,
            alpha=0.8,
        )
        eje.plot(
            x,
            densidad_exponencial(x, tasa),
            color=color,
            linestyle="--",
            label=f"lambda = {tasa}  (media = {np.mean(muestra):.3f})",
        )
    eje.set_title("Distribucion exponencial al modificar lambda (histograma y curva teorica)")
    eje.set_xlabel("x")
    eje.set_ylabel("Densidad")
    eje.set_xlim(0, limite)
    eje.legend(loc="upper right")
    return _guardar(figura, ruta)


def generar_graficas(datos: dict[str, Any]) -> dict[str, Path]:
    directorio = Path(datos["directorio_salida"])
    return {
        "grafica_uniformes": graficar_uniformes(datos, directorio / "uniformes.png"),
        "grafica_exponencial": graficar_exponencial(datos, directorio / "exponencial.png"),
        "grafica_lambdas": graficar_lambdas(datos, directorio / "comparacion_lambdas.png"),
    }
