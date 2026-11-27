from __future__ import annotations

import math
import unittest

import numpy as np

from model import comparacion
from model.aceptacion_rechazo import (
    COMPLEMENTARIA,
    PRINCIPAL,
    Distribucion,
    aceptacion_rechazo,
)
from model.lcg import generar_uniformes


class TestDistribuciones(unittest.TestCase):
    def test_constantes_de_la_guia(self) -> None:
        self.assertEqual(PRINCIPAL.m, 2.0)
        self.assertEqual(COMPLEMENTARIA.m, 3.0)
        self.assertAlmostEqual(PRINCIPAL.eficiencia_teorica, 50.0)
        self.assertAlmostEqual(COMPLEMENTARIA.eficiencia_teorica, 100 / 3)

    def test_m_es_el_maximo_de_f_sobre_g(self) -> None:
        x = np.linspace(0, 1, 10001)
        for distribucion in (PRINCIPAL, COMPLEMENTARIA):
            self.assertAlmostEqual(float(np.max(distribucion.f(x) / distribucion.g(x))), distribucion.m)

    def test_densidad_integra_uno(self) -> None:
        x = np.linspace(0, 1, 100001)
        for distribucion in (PRINCIPAL, COMPLEMENTARIA):
            y = distribucion.f(x)
            area = float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))
            self.assertAlmostEqual(area, 1.0, places=6)

    def test_momentos_teoricos(self) -> None:
        self.assertAlmostEqual(PRINCIPAL.media_teorica, 2 / 3)
        self.assertAlmostEqual(PRINCIPAL.varianza_teorica, 1 / 18)
        self.assertAlmostEqual(COMPLEMENTARIA.media_teorica, 3 / 4)
        self.assertAlmostEqual(COMPLEMENTARIA.varianza_teorica, 3 / 80)

    def test_exponente_invalido(self) -> None:
        with self.assertRaises(ValueError):
            Distribucion("x", -1)


class TestAceptacionRechazo(unittest.TestCase):
    def test_criterio_de_la_guia(self) -> None:
        resultado = aceptacion_rechazo(PRINCIPAL, 1000)
        np.testing.assert_array_equal(
            resultado.aceptados_mascara, resultado.uniformes <= resultado.candidatos
        )
        resultado = aceptacion_rechazo(COMPLEMENTARIA, 1000)
        np.testing.assert_array_equal(
            resultado.aceptados_mascara, resultado.uniformes <= resultado.candidatos**2
        )

    def test_pares_alternados_del_lcg(self) -> None:
        uniformes = generar_uniformes(6)
        resultado = aceptacion_rechazo(PRINCIPAL, 3)
        np.testing.assert_array_equal(resultado.candidatos, uniformes[0::2])
        np.testing.assert_array_equal(resultado.uniformes, uniformes[1::2])

    def test_conteos(self) -> None:
        resultado = aceptacion_rechazo(PRINCIPAL, 5000)
        self.assertEqual(resultado.aceptados + resultado.rechazados, 5000)
        self.assertEqual(resultado.muestra.size, resultado.aceptados)

    def test_eficiencia_cercana_a_la_teorica(self) -> None:
        for distribucion in (PRINCIPAL, COMPLEMENTARIA):
            resultado = aceptacion_rechazo(distribucion, 10000)
            # 4 desviaciones estandar de una proporcion binomial
            p = 1 / distribucion.m
            tolerancia = 4 * math.sqrt(p * (1 - p) / 10000) * 100
            self.assertLess(abs(resultado.eficiencia - distribucion.eficiencia_teorica), tolerancia)

    def test_media_de_la_muestra(self) -> None:
        resumen = aceptacion_rechazo(PRINCIPAL, 10000).resumen()
        self.assertLess(abs(resumen["media_muestra"] - 2 / 3), 0.01)

    def test_candidatos_invalidos(self) -> None:
        with self.assertRaises(ValueError):
            aceptacion_rechazo(PRINCIPAL, 0)


class TestComparacion(unittest.TestCase):
    def test_comparar_candidatos(self) -> None:
        resultado = aceptacion_rechazo(PRINCIPAL, 20)
        registros = [
            {"x": float(x), "u": float(u), "aceptado": int(a)}
            for x, u, a in zip(resultado.candidatos, resultado.uniformes, resultado.aceptados_mascara)
        ]
        self.assertEqual(comparacion.comparar_candidatos(resultado, registros)["diferencias"], 0)
        registros[3]["aceptado"] = 1 - registros[3]["aceptado"]
        self.assertEqual(comparacion.comparar_candidatos(resultado, registros)["diferencias"], 1)


if __name__ == "__main__":
    unittest.main()
