"""Metodo de la Transformada Inversa para la distribucion exponencial."""

from __future__ import annotations

from typing import Any

import numpy as np

LAMBDA_PRINCIPAL = 0.5
TASAS = (0.5, 1.0, 2.0)


def validar_lambda(tasa: float) -> None:
    if not tasa > 0:
        raise ValueError("lambda debe ser mayor que cero")


def exponencial_inversa(uniformes: np.ndarray, tasa: float) -> np.ndarray:
    """Aplica X = -ln(1 - U) / lambda a cada valor uniforme."""
    validar_lambda(tasa)
    uniformes = np.asarray(uniformes, dtype=np.float64)
    if np.any((uniformes < 0.0) | (uniformes >= 1.0)):
        raise ValueError("los valores uniformes deben estar en [0, 1)")
    return -np.log(1.0 - uniformes) / tasa


def densidad_exponencial(x: np.ndarray, tasa: float) -> np.ndarray:
    """f(x) = lambda * exp(-lambda * x) para x >= 0."""
    validar_lambda(tasa)
    x = np.asarray(x, dtype=np.float64)
    return np.where(x >= 0, tasa * np.exp(-tasa * x), 0.0)


def acumulada_exponencial(x: np.ndarray, tasa: float) -> np.ndarray:
    """F(x) = 1 - exp(-lambda * x) para x >= 0."""
    validar_lambda(tasa)
    x = np.asarray(x, dtype=np.float64)
    return np.where(x >= 0, 1.0 - np.exp(-tasa * x), 0.0)


def estadisticas_muestra(valores: np.ndarray) -> dict[str, float]:
    """Media y varianza muestral (n - 1) de una muestra."""
    valores = np.asarray(valores, dtype=np.float64)
    if valores.size < 2:
        raise ValueError("se necesitan al menos dos valores")
    return {
        "media": float(np.mean(valores)),
        "varianza": float(np.var(valores, ddof=1)),
        "minimo": float(np.min(valores)),
        "maximo": float(np.max(valores)),
    }


def estadisticas_uniforme(uniformes: np.ndarray) -> dict[str, float]:
    """Compara la muestra uniforme con U(0,1): media 1/2 y varianza 1/12."""
    muestra = estadisticas_muestra(uniformes)
    return {
        **muestra,
        "media_teorica": 0.5,
        "varianza_teorica": 1 / 12,
        "error_media": error_porcentual(muestra["media"], 0.5),
        "error_varianza": error_porcentual(muestra["varianza"], 1 / 12),
    }


def error_porcentual(experimental: float, teorico: float) -> float:
    if teorico == 0:
        raise ValueError("el valor teorico no puede ser cero")
    return abs(experimental - teorico) / abs(teorico) * 100


def comparar_estadisticas(muestra: np.ndarray, tasa: float) -> dict[str, Any]:
    """Medidas experimentales frente a las teoricas: E[X] = 1/lambda, Var[X] = 1/lambda^2."""
    validar_lambda(tasa)
    experimental = estadisticas_muestra(muestra)
    media_teorica = 1 / tasa
    varianza_teorica = 1 / tasa**2
    return {
        "lambda": tasa,
        "n": int(np.asarray(muestra).size),
        "media_teorica": media_teorica,
        "media_experimental": experimental["media"],
        "error_media": error_porcentual(experimental["media"], media_teorica),
        "varianza_teorica": varianza_teorica,
        "varianza_experimental": experimental["varianza"],
        "error_varianza": error_porcentual(experimental["varianza"], varianza_teorica),
        "minimo": experimental["minimo"],
        "maximo": experimental["maximo"],
    }
