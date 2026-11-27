from __future__ import annotations

import math
import unittest

import numpy as np

from model import comparacion, transformada
from model.lcg import ConfiguracionLCG, generar_uniformes


class TestUniformes(unittest.TestCase):
    def test_primeros_valores(self) -> None:
        valores = generar_uniformes(3)
        esperados = np.array([87628868, 71072467, 2332836374]) / 2**32
        np.testing.assert_array_equal(valores, esperados)

    def test_rango_y_momentos(self) -> None:
        valores = generar_uniformes(10000)
        self.assertTrue(np.all((valores >= 0.0) & (valores < 1.0)))
        estadisticas = transformada.estadisticas_uniforme(valores)
        self.assertLess(estadisticas["error_media"], 2.0)
        self.assertLess(estadisticas["error_varianza"], 3.0)

    def test_parametros_invalidos(self) -> None:
        with self.assertRaises(ValueError):
            ConfiguracionLCG(semilla=-1)
        with self.assertRaises(ValueError):
            generar_uniformes(0)


class TestTransformadaInversa(unittest.TestCase):
    def test_valores_conocidos(self) -> None:
        x = transformada.exponencial_inversa(np.array([0.0, 0.5, 1 - math.exp(-1)]), 0.5)
        self.assertAlmostEqual(x[0], 0.0)
        self.assertAlmostEqual(x[1], 2 * math.log(2))
        self.assertAlmostEqual(x[2], 2.0)

    def test_inversa_de_la_acumulada(self) -> None:
        u = generar_uniformes(1000)
        for tasa in transformada.TASAS:
            x = transformada.exponencial_inversa(u, tasa)
            np.testing.assert_allclose(transformada.acumulada_exponencial(x, tasa), u, atol=1e-12)

    def test_lambda_invalido(self) -> None:
        for tasa in (0.0, -1.0, float("nan")):
            with self.assertRaises(ValueError):
                transformada.exponencial_inversa(np.array([0.5]), tasa)

    def test_uniforme_fuera_de_rango(self) -> None:
        with self.assertRaises(ValueError):
            transformada.exponencial_inversa(np.array([1.0]), 1.0)

    def test_densidad_integra_uno(self) -> None:
        x = np.linspace(0, 40, 200001)
        y = transformada.densidad_exponencial(x, 0.5)
        area = float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))
        self.assertAlmostEqual(area, 1.0, places=4)


class TestEstadisticas(unittest.TestCase):
    def test_teoricas(self) -> None:
        u = generar_uniformes(10000)
        for tasa, media, varianza in ((0.5, 2.0, 4.0), (1.0, 1.0, 1.0), (2.0, 0.5, 0.25)):
            fila = transformada.comparar_estadisticas(transformada.exponencial_inversa(u, tasa), tasa)
            self.assertEqual(fila["media_teorica"], media)
            self.assertEqual(fila["varianza_teorica"], varianza)
            self.assertLess(fila["error_media"], 3.0)
            self.assertLess(fila["error_varianza"], 6.0)

    def test_error_porcentual(self) -> None:
        self.assertAlmostEqual(transformada.error_porcentual(2.1, 2.0), 5.0)


class TestComparacion(unittest.TestCase):
    def test_comparar_muestras(self) -> None:
        u = generar_uniformes(15)
        x = transformada.exponencial_inversa(u, 0.5)
        registros = [{"u": float(a), "x": float(b)} for a, b in zip(u, x)]
        resultado = comparacion.comparar_muestras(u, x, registros)
        self.assertEqual(resultado["diferencias"], 0)
        self.assertEqual(len(resultado["filas"]), 10)

        registros[0]["x"] += 1e-6
        self.assertEqual(comparacion.comparar_muestras(u, x, registros)["diferencias"], 1)


if __name__ == "__main__":
    unittest.main()
