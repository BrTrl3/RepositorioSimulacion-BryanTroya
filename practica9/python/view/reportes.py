"""Exportacion de resultados de la practica 9 a archivos CSV."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from model.aceptacion_rechazo import ResultadoAR


def _guardar(tabla: pd.DataFrame, ruta: Path) -> Path:
    tabla.to_csv(ruta, index=False, encoding="utf-8")
    return ruta


def _tabla_candidatos(resultado: ResultadoAR) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "i": range(1, resultado.generados + 1),
            "x": resultado.candidatos,
            "u": resultado.uniformes,
            "aceptado": resultado.aceptados_mascara,
        }
    )


def exportar_todo(datos: dict[str, Any]) -> dict[str, Path]:
    directorio = Path(datos["directorio_salida"])
    rutas = {
        "candidatos": _guardar(
            _tabla_candidatos(datos["principal"]), directorio / "candidatos_python.csv"
        ),
        "tabla_resultados": _guardar(
            pd.DataFrame(datos["tabla"]), directorio / "tabla_resultados.csv"
        ),
    }

    java = datos["java"]
    if java["disponible"]:
        rutas["comparacion_candidatos"] = _guardar(
            pd.DataFrame(java["candidatos"]["filas"]),
            directorio / "comparacion_python_java.csv",
        )
        rutas["comparacion_resumen"] = _guardar(
            pd.DataFrame(java["resumen"]),
            directorio / "comparacion_resumen_python_java.csv",
        )
    return rutas
