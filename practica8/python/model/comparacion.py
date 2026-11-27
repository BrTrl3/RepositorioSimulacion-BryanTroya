"""Comparacion de los resultados de Python y Java."""

from __future__ import annotations

import math
from typing import Any, Sequence

import numpy as np

TOLERANCIA_RELATIVA = 1e-12
TOLERANCIA_ABSOLUTA = 1e-12


def _iguales(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=TOLERANCIA_RELATIVA, abs_tol=TOLERANCIA_ABSOLUTA)


def comparar_muestras(
    uniformes: np.ndarray,
    exponenciales: np.ndarray,
    registros_java: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Compara U y X valor a valor con los registros exportados por Java."""
    total = min(len(uniformes), len(registros_java))
    diferencias = abs(len(uniformes) - len(registros_java))
    diferencia_maxima = 0.0
    filas: list[dict[str, Any]] = []

    for indice in range(total):
        registro = registros_java[indice]
        u_python = float(uniformes[indice])
        x_python = float(exponenciales[indice])
        coincide = u_python == registro["u"] and _iguales(x_python, registro["x"])
        diferencia_maxima = max(diferencia_maxima, abs(x_python - registro["x"]))
        if not coincide:
            diferencias += 1
        if indice < 10:
            filas.append(
                {
                    "n": indice + 1,
                    "python_u": u_python,
                    "java_u": registro["u"],
                    "python_x": x_python,
                    "java_x": registro["x"],
                    "coincide": coincide,
                }
            )

    return {
        "total": total,
        "diferencias": diferencias,
        "diferencia_maxima_x": diferencia_maxima,
        "filas": filas,
    }


def comparar_estadisticas(
    python: Sequence[dict[str, Any]],
    java: Sequence[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Compara media y varianza experimentales por cada lambda."""
    java_por_lambda = {float(fila["lambda"]): fila for fila in java}
    tabla = []
    for fila in python:
        otra = java_por_lambda.get(float(fila["lambda"]))
        if otra is None:
            tabla.append({"lambda": fila["lambda"], "coincide": False})
            continue
        tabla.append(
            {
                "lambda": fila["lambda"],
                "python_media": fila["media_experimental"],
                "java_media": otra["media"],
                "python_varianza": fila["varianza_experimental"],
                "java_varianza": otra["varianza"],
                "coincide": _iguales(fila["media_experimental"], otra["media"])
                and _iguales(fila["varianza_experimental"], otra["varianza"]),
            }
        )
    return tabla
