"""Comparacion de los resultados de Python y Java."""

from __future__ import annotations

from typing import Any, Sequence

from .aceptacion_rechazo import ResultadoAR


def comparar_candidatos(
    resultado: ResultadoAR,
    registros_java: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Compara X, U y la decision de aceptacion candidato a candidato."""
    total = min(resultado.generados, len(registros_java))
    diferencias = abs(resultado.generados - len(registros_java))
    filas: list[dict[str, Any]] = []

    for indice in range(total):
        registro = registros_java[indice]
        x = float(resultado.candidatos[indice])
        u = float(resultado.uniformes[indice])
        aceptado = bool(resultado.aceptados_mascara[indice])
        coincide = (
            x == registro["x"] and u == registro["u"] and aceptado == bool(registro["aceptado"])
        )
        if not coincide:
            diferencias += 1
        if indice < 10:
            filas.append(
                {
                    "i": indice + 1,
                    "python_x": x,
                    "java_x": registro["x"],
                    "python_u": u,
                    "java_u": registro["u"],
                    "python_aceptado": aceptado,
                    "java_aceptado": bool(registro["aceptado"]),
                    "coincide": coincide,
                }
            )

    return {"total": total, "diferencias": diferencias, "filas": filas}


def comparar_resumen(
    python: Sequence[dict[str, Any]],
    java: Sequence[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Compara aceptados y rechazados por distribucion y N."""
    java_por_clave = {(fila["distribucion"], int(fila["n"])): fila for fila in java}
    tabla = []
    for fila in python:
        otra = java_por_clave.get((fila["distribucion"], fila["n"]))
        tabla.append(
            {
                "distribucion": fila["distribucion"],
                "n": fila["n"],
                "python_aceptados": fila["aceptados"],
                "java_aceptados": int(otra["aceptados"]) if otra else None,
                "python_rechazados": fila["rechazados"],
                "java_rechazados": int(otra["rechazados"]) if otra else None,
                "coincide": otra is not None
                and int(otra["aceptados"]) == fila["aceptados"]
                and int(otra["rechazados"]) == fila["rechazados"],
            }
        )
    return tabla
