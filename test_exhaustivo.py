import math
import unittest
from exhaustivo import enumerar

class Enumeracion(unittest.TestCase):
    def test_distribucion_completa(self):
        frecuencias, optimas = enumerar()
        self.assertEqual(sum(frecuencias.values()), math.comb(31, 6))
        self.assertEqual((min(frecuencias), max(frecuencias)), (1, 13))
        self.assertEqual(frecuencias[13], 3)
        self.assertEqual(len(set(optimas)), 3)
        self.assertIn((5, 9, 10, 15, 19, 20), optimas)
