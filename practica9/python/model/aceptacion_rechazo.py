"""Metodo de aceptacion-rechazo de Von Neumann.

Distribucion objetivo f(x) = (k + 1) x^k en [0, 1] y distribucion propuesta
g(x) = 1 (uniforme). La constante es M = max f(x)/g(x) = k + 1, por lo que
R = f(X) / (M g(X)) = X^k:

    k = 1  ->  f(x) = 2x,    M = 2, criterio U <= X,   eficiencia teorica 50 %
    k = 2  ->  f(x) = 3x^2,  M = 3, criterio U <= X^2, eficiencia teorica 33.33 %
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .lcg import ConfiguracionLCG, generar_uniformes

TAMANOS = (1000, 5000, 10000)


@dataclass(frozen=True)
class Distribucion:
    nombre: str
    exponente: int

    def __post_init__(self) -> None:
        if self.exponente < 0:
            raise ValueError("el exponente debe ser mayor o igual que cero")

    @property
    def m(self) -> float:
        """M = max f(x) / g(x), alcanzado en x = 1."""
        return float(self.exponente + 1)

    @property
    def eficiencia_teorica(self) -> float:
        return 100.0 / self.m

    @property
    def media_teorica(self) -> float:
        k = self.exponente
        return (k + 1) / (k + 2)

    @property
    def varianza_teorica(self) -> float:
        k = self.exponente
        return (k + 1) / (k + 3) - self.media_teorica**2

    def f(self, x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=np.float64)
        dentro = (x >= 0) & (x <= 1)
        return np.where(dentro, (self.exponente + 1) * x**self.exponente, 0.0)

    @staticmethod
    def g(x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=np.float64)
        return np.where((x >= 0) & (x <= 1), 1.0, 0.0)


PRINCIPAL = Distribucion("f(x) = 2x", 1)
COMPLEMENTARIA = Distribucion("f(x) = 3x^2", 2)
DISTRIBUCIONES = (PRINCIPAL, COMPLEMENTARIA)


@dataclass
class ResultadoAR:
    distribucion: Distribucion
    candidatos: np.ndarray  # X generados con g(x)
    uniformes: np.ndarray  # U usados en el criterio
    aceptados_mascara: np.ndarray

    @property
    def generados(self) -> int:
        return int(self.candidatos.size)

    @property
    def aceptados(self) -> int:
        return int(np.count_nonzero(self.aceptados_mascara))

    @property
    def rechazados(self) -> int:
        return self.generados - self.aceptados

    @property
    def eficiencia(self) -> float:
        """E = NA / NG * 100."""
        return self.aceptados / self.generados * 100

    @property
    def muestra(self) -> np.ndarray:
        return self.candidatos[self.aceptados_mascara]

    def resumen(self) -> dict[str, float | int | str]:
        muestra = self.muestra
        teorica = self.distribucion.eficiencia_teorica
        return {
            "distribucion": self.distribucion.nombre,
            "m": self.distribucion.m,
            "n": self.generados,
            "aceptados": self.aceptados,
            "rechazados": self.rechazados,
            "eficiencia": self.eficiencia,
            "eficiencia_teorica": teorica,
            "diferencia": self.eficiencia - teorica,
            "media_teorica": self.distribucion.media_teorica,
            "media_muestra": float(np.mean(muestra)) if muestra.size else float("nan"),
            "varianza_teorica": self.distribucion.varianza_teorica,
            "varianza_muestra": float(np.var(muestra, ddof=1)) if muestra.size > 1 else float("nan"),
        }


def aceptacion_rechazo(
    distribucion: Distribucion,
    candidatos: int,
    configuracion: ConfiguracionLCG | None = None,
) -> ResultadoAR:
    """Genera `candidatos` pares (X, U) con el LCG y aplica el criterio U <= R.

    Los uniformes se toman de forma alternada de una sola secuencia:
    X_i = u_(2i-1) y U_i = u_(2i).
    """
    if candidatos <= 0:
        raise ValueError("el numero de candidatos debe ser mayor que cero")

    uniformes = generar_uniformes(2 * candidatos, configuracion)
    x = uniformes[0::2]
    u = uniformes[1::2]
    razon = distribucion.f(x) / (distribucion.m * distribucion.g(x))
    return ResultadoAR(distribucion, x, u, u <= razon)
