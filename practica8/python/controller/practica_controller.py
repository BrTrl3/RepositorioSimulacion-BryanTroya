"""Controlador de la practica 8: orquesta uniformes, transformada inversa y comparacion."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any

import pandas as pd

from model import comparacion, transformada
from model.lcg import CANTIDAD_POR_DEFECTO, ConfiguracionLCG, generar_uniformes

BASE_DIR = Path(__file__).resolve().parent.parent.parent
JAVA_DIR = BASE_DIR / "java"
RESULTADOS_DIR = BASE_DIR / "resultados"


class ErrorJava(Exception):
    """Error controlado cuando no es posible ejecutar la implementacion Java."""


def ejecutar_practica(
    cantidad: int = CANTIDAD_POR_DEFECTO,
    tasa: float = transformada.LAMBDA_PRINCIPAL,
    intentar_java: bool = True,
    directorio_salida: Path | str | None = None,
) -> dict[str, Any]:
    transformada.validar_lambda(tasa)
    salida = Path(directorio_salida) if directorio_salida is not None else RESULTADOS_DIR
    salida.mkdir(parents=True, exist_ok=True)

    # 1. Generacion de variables uniformes
    uniformes = generar_uniformes(cantidad, ConfiguracionLCG())

    # 2. Transformada inversa con el lambda principal
    exponenciales = transformada.exponencial_inversa(uniformes, tasa)

    # 4 y 5. Comparacion de estadisticas para cada lambda (mismos U para todas)
    tasas = sorted({*transformada.TASAS, tasa})
    muestras = {t: transformada.exponencial_inversa(uniformes, t) for t in tasas}
    tabla = [transformada.comparar_estadisticas(muestras[t], t) for t in tasas]

    datos_java: dict[str, Any] = {"disponible": False, "error": "omitido con --sin-java"}
    if intentar_java:
        try:
            datos_java = _comparar_con_java(cantidad, tasa, uniformes, exponenciales, tabla, salida)
        except ErrorJava as error:
            datos_java = {"disponible": False, "error": str(error)}

    return {
        "cantidad": cantidad,
        "lambda": tasa,
        "uniformes": uniformes,
        "estadisticas_uniforme": transformada.estadisticas_uniforme(uniformes),
        "exponenciales": exponenciales,
        "principal": transformada.comparar_estadisticas(exponenciales, tasa),
        "muestras": muestras,
        "tabla": tabla,
        "java": datos_java,
        "directorio_salida": salida,
    }


def _comparar_con_java(
    cantidad: int,
    tasa: float,
    uniformes: Any,
    exponenciales: Any,
    tabla: list[dict[str, Any]],
    salida: Path,
) -> dict[str, Any]:
    directorio_java = salida / "java"
    ejecutar_java(cantidad, tasa, directorio_java)

    muestra = _leer_csv(directorio_java / "muestra_java.csv")
    estadisticas = _leer_csv(directorio_java / "estadisticas_java.csv")
    return {
        "disponible": True,
        "muestra": comparacion.comparar_muestras(
            uniformes, exponenciales, muestra.to_dict("records")
        ),
        "estadisticas": comparacion.comparar_estadisticas(
            tabla, estadisticas.to_dict("records")
        ),
    }


def _leer_csv(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        raise ErrorJava(f"Java no genero el archivo esperado: {ruta.name}")
    return pd.read_csv(ruta, float_precision="round_trip")


def ejecutar_java(cantidad: int, tasa: float, directorio: Path) -> None:
    java = shutil.which("java")
    javac = shutil.which("javac")
    if java is None or javac is None:
        raise ErrorJava("no se encontro Java en el PATH; instale un JDK o use --sin-java")

    compilar_java(javac)
    _ejecutar(
        [
            java,
            "-cp",
            str(JAVA_DIR),
            "Main",
            "--count",
            str(cantidad),
            "--lambda",
            repr(float(tasa)),
            "--output-dir",
            str(directorio),
        ],
        "la ejecucion de Java fallo",
    )


def compilar_java(javac: str) -> None:
    fuentes = sorted(JAVA_DIR.rglob("*.java"))
    if not fuentes:
        raise ErrorJava("no se encontraron archivos Java")
    if not any(_necesita_compilacion(fuente) for fuente in fuentes):
        return

    _ejecutar(
        [javac, "-encoding", "UTF-8", "-d", str(JAVA_DIR), *map(str, fuentes)],
        "la compilacion de Java fallo",
    )


def _necesita_compilacion(fuente: Path) -> bool:
    clase = fuente.with_suffix(".class")
    return not clase.exists() or fuente.stat().st_mtime > clase.stat().st_mtime


def _ejecutar(comando: list[str], mensaje: str) -> None:
    try:
        subprocess.run(
            comando,
            cwd=BASE_DIR,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except subprocess.CalledProcessError as error:
        detalle = (error.stderr or error.stdout or "").strip()
        raise ErrorJava(f"{mensaje}: {detalle}") from error
