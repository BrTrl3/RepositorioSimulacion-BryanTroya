"""Vista de consola de la practica 9."""

from __future__ import annotations

from typing import Any, Sequence

from model.aceptacion_rechazo import DISTRIBUCIONES, ResultadoAR


def _titulo(texto: str) -> None:
    print("-" * 78)
    print(texto)
    print("-" * 78)


def mostrar_encabezado(datos: dict[str, Any]) -> None:
    print("=" * 78)
    print("PRACTICA 9 - METODO DE ACEPTACION-RECHAZO DE VON NEUMANN")
    print("=" * 78)
    print("Propuesta g(x) = 1 en [0,1]      Aceptar X si U <= f(X) / (M g(X))")
    for distribucion in DISTRIBUCIONES:
        print(
            f"  {distribucion.nombre:<12}  M = {distribucion.m:.0f}   "
            f"eficiencia teorica = {distribucion.eficiencia_teorica:.2f} %"
        )
    print(f"Semilla del LCG = {datos['semilla']}")
    print(f"Candidatos N    = {', '.join(f'{n:,}' for n in datos['tamanos'])}")
    print()


def mostrar_candidatos(resultado: ResultadoAR) -> None:
    distribucion = resultado.distribucion
    _titulo(f"PRIMEROS 10 CANDIDATOS ({distribucion.nombre}, N = {resultado.generados:,})")
    print(f"{'i':>3}  {'X':>10}  {'U':>10}  {'R = f/(Mg)':>11}  Decision")
    for indice in range(min(10, resultado.generados)):
        x = resultado.candidatos[indice]
        razon = float(distribucion.f(x) / distribucion.m)
        decision = "aceptado" if resultado.aceptados_mascara[indice] else "rechazado"
        print(
            f"{indice + 1:>3}  {x:>10.6f}  {resultado.uniformes[indice]:>10.6f}  "
            f"{razon:>11.6f}  {decision}"
        )
    print()


def mostrar_tabla(tabla: Sequence[dict[str, Any]]) -> None:
    _titulo("RESULTADOS DE LAS SIMULACIONES")
    actual = None
    for fila in tabla:
        if fila["distribucion"] != actual:
            if actual is not None:
                print()
            actual = fila["distribucion"]
            print(
                f"{actual}  (M = {fila['m']:.0f}, eficiencia teorica = "
                f"{fila['eficiencia_teorica']:.2f} %)"
            )
            print(
                f"  {'Candidatos':>10}  {'Aceptados':>9}  {'Rechazados':>10}  "
                f"{'Eficiencia':>10}  {'Dif. teorica':>12}"
            )
        print(
            f"  {fila['n']:>10,}  {fila['aceptados']:>9,}  {fila['rechazados']:>10,}  "
            f"{fila['eficiencia']:>9.2f}%  {fila['diferencia']:>+11.2f}%"
        )
    print()


def mostrar_medidas(tabla: Sequence[dict[str, Any]]) -> None:
    _titulo("MEDIDAS DE LA MUESTRA ACEPTADA")
    print(
        f"{'Distribucion':<12}  {'N':>6}  {'Media':>8}  {'Teorica':>8}  "
        f"{'Varianza':>9}  {'Teorica':>8}"
    )
    for fila in tabla:
        print(
            f"{fila['distribucion']:<12}  {fila['n']:>6}  {fila['media_muestra']:>8.4f}  "
            f"{fila['media_teorica']:>8.4f}  {fila['varianza_muestra']:>9.5f}  "
            f"{fila['varianza_teorica']:>8.5f}"
        )
    print()


def mostrar_comparacion_java(java: dict[str, Any]) -> None:
    _titulo("COMPARACION PYTHON vs JAVA")
    if not java["disponible"]:
        print(f"Comparacion no disponible: {java['error']}")
        print()
        return

    candidatos = java["candidatos"]
    print(
        f"Candidatos comparados (f(x) = 2x): {candidatos['total']:,}   "
        f"Diferencias: {candidatos['diferencias']}"
    )
    print()
    print(
        f"{'Distribucion':<12}  {'N':>6}  {'Acept. Py':>9}  {'Acept. Java':>11}  "
        f"{'Coincide':>8}"
    )
    for fila in java["resumen"]:
        java_aceptados = fila["java_aceptados"] if fila["java_aceptados"] is not None else "-"
        print(
            f"{fila['distribucion']:<12}  {fila['n']:>6}  {fila['python_aceptados']:>9}  "
            f"{java_aceptados:>11}  {'si' if fila['coincide'] else 'no':>8}"
        )
    print()


def mostrar_archivos(rutas: dict[str, Any]) -> None:
    _titulo("ARCHIVOS GENERADOS")
    for nombre, ruta in rutas.items():
        print(f"  {nombre}: {ruta}")
    print()
