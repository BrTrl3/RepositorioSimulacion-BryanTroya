"""Controlador de la practica 9: orquesta las simulaciones de aceptacion-rechazo."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any, Sequence

import pandas as pd

from model import comparacion
from model.aceptacion_rechazo import (
    DISTRIBUCIONES,
    PRINCIPAL,
    TAMANOS,
    ResultadoAR,
    aceptacion_rechazo,
)
from model.lcg import ConfiguracionLCG

BASE_DIR = Path(__file__).resolve().parent.parent.parent
JAVA_DIR = BASE_DIR / "java"
RESULTADOS_DIR = BASE_DIR / "resultados"


class ErrorJava(Exception):
    """Error controlado cuando no es posible ejecutar la implementacion Java."""


def ejecutar_practica(
    tamanos: Sequence[int] = TAMANOS,
    semilla: int = 12345,
    intentar_java: bool = True,
    directorio_salida: Path | str | None = None,
) -> dict[str, Any]:
    tamanos = sorted(set(tamanos))
    if not tamanos or tamanos[0] <= 0:
        raise ValueError("los tamanos deben ser mayores que cero")
    configuracion = ConfiguracionLCG(semilla=semilla)
    salida = Path(directorio_salida) if directorio_salida is not None else RESULTADOS_DIR
    salida.mkdir(parents=True, exist_ok=True)

    # Cada simulacion empieza desde la misma semilla para que sea reproducible.
    resultados: dict[str, dict[int, ResultadoAR]] = {
        distribucion.nombre: {
            n: aceptacion_rechazo(distribucion, n, configuracion) for n in tamanos
        }
        for distribucion in DISTRIBUCIONES
    }
    tabla = [r.resumen() for por_n in resultados.values() for r in por_n.values()]
    principal = resultados[PRINCIPAL.nombre][tamanos[-1]]

    datos_java: dict[str, Any] = {"disponible": False, "error": "omitido con --sin-java"}
    if intentar_java:
        try:
            datos_java = _comparar_con_java(tamanos, semilla, principal, tabla, salida)
        except ErrorJava as error:
            datos_java = {"disponible": False, "error": str(error)}

    return {
        "tamanos": tamanos,
        "semilla": semilla,
        "resultados": resultados,
        "principal": principal,
        "tabla": tabla,
        "java": datos_java,
        "directorio_salida": salida,
    }


def _comparar_con_java(
    tamanos: Sequence[int],
    semilla: int,
    principal: ResultadoAR,
    tabla: list[dict[str, Any]],
    salida: Path,
) -> dict[str, Any]:
    directorio_java = salida / "java"
    ejecutar_java(tamanos, semilla, directorio_java)

    candidatos = _leer_csv(directorio_java / "candidatos_java.csv")
    resumen = _leer_csv(directorio_java / "resumen_java.csv")
    return {
        "disponible": True,
        "candidatos": comparacion.comparar_candidatos(principal, candidatos.to_dict("records")),
        "resumen": comparacion.comparar_resumen(tabla, resumen.to_dict("records")),
    }


def _leer_csv(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        raise ErrorJava(f"Java no genero el archivo esperado: {ruta.name}")
    return pd.read_csv(ruta, float_precision="round_trip")


def ejecutar_java(tamanos: Sequence[int], semilla: int, directorio: Path) -> None:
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
            "--sizes",
            ",".join(map(str, tamanos)),
            "--seed",
            str(semilla),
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
