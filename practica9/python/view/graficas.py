"""Vista grafica de la practica 9."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from model.aceptacion_rechazo import PRINCIPAL, ResultadoAR

AZUL = "#2a78d6"
NARANJA = "#eb6834"
VERDE = "#1f9e6e"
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

X_CURVA = np.linspace(0, 1, 300)


def _guardar(figura: Any, ruta: Path) -> Path:
    figura.tight_layout()
    figura.savefig(ruta, dpi=150)
    plt.close(figura)
    return ruta


def _dispersion(eje: Any, resultado: ResultadoAR) -> None:
    distribucion = resultado.distribucion
    altura = resultado.uniformes * distribucion.m  # U * M * g(X)
    aceptado = resultado.aceptados_mascara
    eje.scatter(
        resultado.candidatos[aceptado], altura[aceptado], s=3, color=AZUL,
        alpha=0.6, linewidths=0, label=f"Aceptados ({resultado.aceptados:,})",
    )
    eje.scatter(
        resultado.candidatos[~aceptado], altura[~aceptado], s=3, color=NARANJA,
        alpha=0.6, linewidths=0, label=f"Rechazados ({resultado.rechazados:,})",
    )
    eje.plot(X_CURVA, distribucion.f(X_CURVA), color=TEXTO, label=distribucion.nombre)
    eje.axhline(distribucion.m, color=TEXTO_SECUNDARIO, linestyle="--", linewidth=1.2,
                label=f"M g(x) = {distribucion.m:.0f}")
    eje.set_xlim(0, 1)
    eje.set_ylim(0, distribucion.m * 1.12)
    eje.set_title(
        f"{distribucion.nombre}: eficiencia {resultado.eficiencia:.2f} % "
        f"(teorica {distribucion.eficiencia_teorica:.2f} %)"
    )
    eje.set_xlabel("X candidato")
    eje.set_ylabel("U · M · g(X)")
    eje.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncols=2, fontsize=8, markerscale=3)


def _histograma(eje: Any, resultado: ResultadoAR, titulo: str | None = None) -> None:
    distribucion = resultado.distribucion
    eje.hist(
        resultado.muestra, bins=25, range=(0, 1), density=True, color=AZUL,
        edgecolor=FONDO, label="Muestra aceptada",
    )
    eje.plot(X_CURVA, distribucion.f(X_CURVA), color=NARANJA, label=f"{distribucion.nombre} teorica")
    eje.set_xlim(0, 1)
    eje.set_title(titulo or f"Histograma de la muestra aceptada: {distribucion.nombre}")
    eje.set_xlabel("x")
    eje.set_ylabel("Densidad")
    eje.grid(axis="x", visible=False)
    eje.legend(loc="upper left", fontsize=8)


def graficar_aceptados_rechazados(datos: dict[str, Any], ruta: Path) -> Path:
    mayor = datos["tamanos"][-1]
    resultados = [por_n[mayor] for por_n in datos["resultados"].values()]
    figura, ejes = plt.subplots(1, len(resultados), figsize=(6 * len(resultados), 5.6))
    for eje, resultado in zip(np.atleast_1d(ejes), resultados):
        _dispersion(eje, resultado)
    return _guardar(figura, ruta)


def graficar_histogramas(datos: dict[str, Any], ruta: Path) -> Path:
    mayor = datos["tamanos"][-1]
    resultados = [por_n[mayor] for por_n in datos["resultados"].values()]
    figura, ejes = plt.subplots(1, len(resultados), figsize=(6 * len(resultados), 4.5))
    for eje, resultado in zip(np.atleast_1d(ejes), resultados):
        _histograma(eje, resultado)
    return _guardar(figura, ruta)


def graficar_histogramas_n(datos: dict[str, Any], ruta: Path) -> Path:
    por_n = datos["resultados"][PRINCIPAL.nombre]
    figura, ejes = plt.subplots(1, len(por_n), figsize=(5 * len(por_n), 4.2), sharey=True)
    for eje, (n, resultado) in zip(np.atleast_1d(ejes), por_n.items()):
        _histograma(eje, resultado, f"N = {n:,} candidatos ({resultado.aceptados:,} aceptados)")
    return _guardar(figura, ruta)


def graficar_eficiencia(datos: dict[str, Any], ruta: Path) -> Path:
    tamanos = datos["tamanos"]
    posiciones = np.arange(len(tamanos))
    ancho = 0.38
    figura, eje = plt.subplots(figsize=(8, 4.5))
    for desplazamiento, color, por_n in zip((-ancho / 2, ancho / 2), (AZUL, VERDE),
                                            datos["resultados"].values()):
        resultados = [por_n[n] for n in tamanos]
        distribucion = resultados[0].distribucion
        barras = eje.bar(
            posiciones + desplazamiento, [r.eficiencia for r in resultados], width=ancho,
            color=color, label=f"{distribucion.nombre} (experimental)",
        )
        eje.bar_label(barras, fmt="%.2f%%", fontsize=8, padding=2)
        eje.axhline(distribucion.eficiencia_teorica, color=color, linestyle="--", linewidth=1.2,
                    label=f"Teorica {distribucion.eficiencia_teorica:.2f} %")
    eje.set_xticks(posiciones, [f"{n:,}" for n in tamanos])
    eje.set_xlabel("Numero de candidatos N")
    eje.set_ylabel("Eficiencia (%)")
    eje.set_ylim(0, 65)
    eje.set_title("Eficiencia experimental frente a la teorica")
    eje.grid(axis="x", visible=False)
    eje.legend(loc="upper right", fontsize=8, ncols=2)
    return _guardar(figura, ruta)


def generar_graficas(datos: dict[str, Any]) -> dict[str, Path]:
    directorio = Path(datos["directorio_salida"])
    return {
        "grafica_aceptados_rechazados": graficar_aceptados_rechazados(
            datos, directorio / "aceptados_rechazados.png"
        ),
        "grafica_histogramas": graficar_histogramas(datos, directorio / "histogramas.png"),
        "grafica_histogramas_n": graficar_histogramas_n(datos, directorio / "histogramas_por_n.png"),
        "grafica_eficiencia": graficar_eficiencia(datos, directorio / "eficiencia.png"),
    }
