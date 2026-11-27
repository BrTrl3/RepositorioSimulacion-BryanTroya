"""Vista de consola de la practica 8."""

from __future__ import annotations

from typing import Any, Sequence


def _titulo(texto: str) -> None:
    print("-" * 78)
    print(texto)
    print("-" * 78)


def mostrar_encabezado(datos: dict[str, Any]) -> None:
    print("=" * 78)
    print("PRACTICA 8 - TRANSFORMADA INVERSA: DISTRIBUCION EXPONENCIAL")
    print("=" * 78)
    print("X = -ln(1 - U) / lambda        U ~ U(0,1)")
    print(f"Cantidad de valores = {datos['cantidad']:,}")
    print(f"Lambda principal    = {datos['lambda']}")
    print()


def mostrar_uniformes(datos: dict[str, Any]) -> None:
    estadisticas = datos["estadisticas_uniforme"]
    _titulo("1. GENERACION DE VARIABLES UNIFORMES U(0,1)")
    print(f"{'Medida':<10} {'Experimental':>14} {'Teorica':>12} {'Error %':>10}")
    print(
        f"{'Media':<10} {estadisticas['media']:>14.6f} "
        f"{estadisticas['media_teorica']:>12.6f} {estadisticas['error_media']:>9.4f}%"
    )
    print(
        f"{'Varianza':<10} {estadisticas['varianza']:>14.6f} "
        f"{estadisticas['varianza_teorica']:>12.6f} {estadisticas['error_varianza']:>9.4f}%"
    )
    print(f"Minimo = {estadisticas['minimo']:.6f}   Maximo = {estadisticas['maximo']:.6f}")
    print()


def mostrar_transformada(datos: dict[str, Any]) -> None:
    _titulo(f"2. TRANSFORMADA INVERSA (lambda = {datos['lambda']})")
    print(f"{'n':>3}  {'U':>12}  {'X = -ln(1-U)/lambda':>20}")
    for indice in range(min(10, datos["cantidad"])):
        print(
            f"{indice + 1:>3}  {datos['uniformes'][indice]:>12.8f}  "
            f"{datos['exponenciales'][indice]:>20.8f}"
        )
    print(f"Cantidad de datos generados: {len(datos['exponenciales']):,}")
    print()


def mostrar_estadisticas(fila: dict[str, Any]) -> None:
    _titulo(f"4. COMPARACION DE MEDIDAS ESTADISTICAS (lambda = {fila['lambda']})")
    print(f"{'Medida':<10} {'Experimental':>14} {'Teorica':>12} {'Error %':>10}")
    print(
        f"{'Media':<10} {fila['media_experimental']:>14.6f} "
        f"{fila['media_teorica']:>12.6f} {fila['error_media']:>9.4f}%"
    )
    print(
        f"{'Varianza':<10} {fila['varianza_experimental']:>14.6f} "
        f"{fila['varianza_teorica']:>12.6f} {fila['error_varianza']:>9.4f}%"
    )
    print()


def mostrar_tabla_lambdas(tabla: Sequence[dict[str, Any]]) -> None:
    _titulo("5. EXPERIMENTACION CON DIFERENTES VALORES DE LAMBDA")
    print(
        f"{'lambda':>6}  {'Media teo':>10}  {'Media exp':>10}  {'Err %':>7}  "
        f"{'Var teo':>9}  {'Var exp':>9}  {'Err %':>7}"
    )
    for fila in tabla:
        print(
            f"{fila['lambda']:>6.2f}  {fila['media_teorica']:>10.4f}  "
            f"{fila['media_experimental']:>10.4f}  {fila['error_media']:>7.3f}  "
            f"{fila['varianza_teorica']:>9.4f}  {fila['varianza_experimental']:>9.4f}  "
            f"{fila['error_varianza']:>7.3f}"
        )
    print()


def mostrar_comparacion_java(java: dict[str, Any]) -> None:
    _titulo("COMPARACION PYTHON vs JAVA")
    if not java["disponible"]:
        print(f"Comparacion no disponible: {java['error']}")
        print()
        return

    muestra = java["muestra"]
    print(
        f"{'n':>3}  {'Python U':>12}  {'Java U':>12}  "
        f"{'Python X':>14}  {'Java X':>14}  {'Coincide':>8}"
    )
    for fila in muestra["filas"]:
        print(
            f"{fila['n']:>3}  {fila['python_u']:>12.8f}  {fila['java_u']:>12.8f}  "
            f"{fila['python_x']:>14.10f}  {fila['java_x']:>14.10f}  "
            f"{'si' if fila['coincide'] else 'no':>8}"
        )
    print(
        f"Valores comparados: {muestra['total']:,}   "
        f"Diferencias: {muestra['diferencias']}   "
        f"Diferencia maxima en X: {muestra['diferencia_maxima_x']:.2e}"
    )
    print()
    print(f"{'lambda':>6}  {'Media Python':>14}  {'Media Java':>14}  {'Coincide':>8}")
    for fila in java["estadisticas"]:
        print(
            f"{fila['lambda']:>6.2f}  {fila.get('python_media', float('nan')):>14.10f}  "
            f"{fila.get('java_media', float('nan')):>14.10f}  "
            f"{'si' if fila['coincide'] else 'no':>8}"
        )
    print()


def mostrar_archivos(rutas: dict[str, Any]) -> None:
    _titulo("ARCHIVOS GENERADOS")
    for nombre, ruta in rutas.items():
        print(f"  {nombre}: {ruta}")
    print()
