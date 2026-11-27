"""Exportacion de resultados de la practica 8 a archivos CSV."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd


def _guardar(tabla: pd.DataFrame, ruta: Path) -> Path:
    tabla.to_csv(ruta, index=False, encoding="utf-8")
    return ruta


def _tabla_muestra(datos: dict[str, Any]) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "n": range(1, datos["cantidad"] + 1),
            "u": datos["uniformes"],
            "x": datos["exponenciales"],
        }
    )


def _tabla_lambdas(tabla: list[dict[str, Any]]) -> pd.DataFrame:
    columnas = [
        "lambda",
        "media_teorica",
        "media_experimental",
        "error_media",
        "varianza_teorica",
        "varianza_experimental",
        "error_varianza",
    ]
    return pd.DataFrame(tabla)[columnas]


def exportar_todo(datos: dict[str, Any]) -> dict[str, Path]:
    directorio = Path(datos["directorio_salida"])
    rutas = {
        "muestra": _guardar(_tabla_muestra(datos), directorio / "muestra_python.csv"),
        "uniforme": _guardar(
            pd.DataFrame([datos["estadisticas_uniforme"]]),
            directorio / "estadisticas_uniforme.csv",
        ),
        "tabla_lambdas": _guardar(
            _tabla_lambdas(datos["tabla"]), directorio / "tabla_comparativa.csv"
        ),
    }

    java = datos["java"]
    if java["disponible"]:
        rutas["comparacion_muestra"] = _guardar(
            pd.DataFrame(java["muestra"]["filas"]),
            directorio / "comparacion_python_java.csv",
        )
        rutas["comparacion_estadisticas"] = _guardar(
            pd.DataFrame(java["estadisticas"]),
            directorio / "comparacion_estadisticas_python_java.csv",
        )
    return rutas
