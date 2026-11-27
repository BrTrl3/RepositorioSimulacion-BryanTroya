"""Punto de entrada de la practica 9."""

from __future__ import annotations

import argparse
from pathlib import Path

from controller import practica_controller
from model.aceptacion_rechazo import TAMANOS
from view import consola, graficas, reportes

BASE_DIR = Path(__file__).resolve().parent.parent


def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generacion de variables aleatorias con aceptacion-rechazo de Von Neumann."
    )
    parser.add_argument(
        "--tamanos",
        type=int,
        nargs="+",
        default=list(TAMANOS),
        help="numeros de candidatos a simular (por defecto: 1000 5000 10000)",
    )
    parser.add_argument(
        "--semilla",
        type=int,
        default=12345,
        help="semilla del LCG (por defecto: 12345)",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=BASE_DIR / "resultados",
        help="directorio de salida (por defecto: practica9/resultados)",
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
            tamanos=argumentos.tamanos,
            semilla=argumentos.semilla,
            intentar_java=not argumentos.sin_java,
            directorio_salida=argumentos.salida,
        )
    except ValueError as error:
        print(f"Error en los parametros: {error}")
        return 2

    consola.mostrar_encabezado(datos)
    consola.mostrar_candidatos(datos["principal"])
    consola.mostrar_tabla(datos["tabla"])
    consola.mostrar_medidas(datos["tabla"])
    consola.mostrar_comparacion_java(datos["java"])

    rutas = reportes.exportar_todo(datos)
    if not argumentos.sin_graficas:
        rutas.update(graficas.generar_graficas(datos))
    consola.mostrar_archivos(rutas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
