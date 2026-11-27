"""Punto de entrada de la practica 8."""

from __future__ import annotations

import argparse
from pathlib import Path

from controller import practica_controller
from model.lcg import CANTIDAD_POR_DEFECTO
from model.transformada import LAMBDA_PRINCIPAL
from view import consola, graficas, reportes

BASE_DIR = Path(__file__).resolve().parent.parent


def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generacion de variables exponenciales con la Transformada Inversa."
    )
    parser.add_argument(
        "--cantidad",
        type=int,
        default=CANTIDAD_POR_DEFECTO,
        help="cantidad de valores a generar (por defecto: 10000)",
    )
    parser.add_argument(
        "--lambda",
        dest="tasa",
        type=float,
        default=LAMBDA_PRINCIPAL,
        help="tasa lambda de la muestra principal (por defecto: 0.5)",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=BASE_DIR / "resultados",
        help="directorio de salida (por defecto: practica8/resultados)",
    )
    parser.add_argument(
        "--sin-java",
        action="store_true",
        help="no compilar ni ejecutar la version Java",
    )
    parser.add_argument(
        "--sin-graficas",
        action="store_true",
        help="no generar las graficas PNG",
    )
    return parser


def main() -> int:
    argumentos = crear_parser().parse_args()
    try:
        datos = practica_controller.ejecutar_practica(
            cantidad=argumentos.cantidad,
            tasa=argumentos.tasa,
            intentar_java=not argumentos.sin_java,
            directorio_salida=argumentos.salida,
        )
    except ValueError as error:
        print(f"Error en los parametros: {error}")
        return 2

    consola.mostrar_encabezado(datos)
    consola.mostrar_uniformes(datos)
    consola.mostrar_transformada(datos)
    consola.mostrar_estadisticas(datos["principal"])
    consola.mostrar_tabla_lambdas(datos["tabla"])
    consola.mostrar_comparacion_java(datos["java"])

    rutas = reportes.exportar_todo(datos)
    if not argumentos.sin_graficas:
        rutas.update(graficas.generar_graficas(datos))
    consola.mostrar_archivos(rutas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
