import csv
import unittest
from pathlib import Path
from experimento import variantes, suites, discrepancias, especificacion, tarifa

class PruebasExperimento(unittest.TestCase):
    def test_contrato(self):
        esperado = [2]*10 + [5]*10 + [8]*11
        self.assertEqual([tarifa(x) for x in range(31)], esperado)
        self.assertEqual([especificacion(x) for x in range(31)], esperado)

    def test_decisiones_por_variante(self):
        casos = list(variantes())
        self.assertEqual(len({nombre for nombre, _ in casos}), 15)
        for nombre, funcion in casos:
            for politica, entradas in suites.items():
                with self.subTest(variante=nombre, politica=politica):
                    self.assertEqual(len(set(entradas)), 6)
                    umbral = nombre.startswith(('a+', 'a-', 'b+', 'b-'))
                    detectada = (nombre in ('baja', 'media', 'alta') or
                                 (umbral and politica == 'frontera') or
                                 (nombre.startswith('local') and politica == 'interior'))
                    self.assertEqual(bool(discrepancias(funcion, entradas)), detectada)
                    self.assertEqual(bool(discrepancias(funcion, range(31))), nombre != 'control')

    def test_resultados_publicados(self):
        with Path(__file__).with_name('resultados.csv').open() as archivo:
            filas = list(csv.DictReader(archivo))
        self.assertEqual(len(filas), 30)
        for politica, total in [('interior', 6), ('frontera', 11)]:
            self.assertEqual(sum(f['decision']=='devolver' and f['politica']==politica for f in filas), total)
