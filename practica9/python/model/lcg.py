"""Generador de numeros uniformes U(0,1) mediante un generador congruencial lineal."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

CANTIDAD_POR_DEFECTO = 10000


@dataclass(frozen=True)
class ConfiguracionLCG:
    a: int = 1664525
    c: int = 1013904223
    m: int = 2**32
    semilla: int = 12345

    def __post_init__(self) -> None:
        if self.a <= 0:
            raise ValueError("a debe ser mayor que cero")
        if self.c < 0:
            raise ValueError("c no puede ser negativo")
        if self.m <= 1:
            raise ValueError("m debe ser mayor que uno")
        if not 0 <= self.semilla < self.m:
            raise ValueError("la semilla debe cumplir 0 <= semilla < m")


def generar_uniformes(
    cantidad: int = CANTIDAD_POR_DEFECTO,
    configuracion: ConfiguracionLCG | None = None,
) -> np.ndarray:
    """Genera `cantidad` valores u_n = x_n / m en el intervalo [0, 1)."""
    if cantidad <= 0:
        raise ValueError("cantidad debe ser mayor que cero")

    configuracion = configuracion or ConfiguracionLCG()
    a, c, m = configuracion.a, configuracion.c, configuracion.m
    actual = configuracion.semilla
    estados = np.empty(cantidad, dtype=np.float64)
    for indice in range(cantidad):
        actual = (a * actual + c) % m
        estados[indice] = actual
    return estados / m
