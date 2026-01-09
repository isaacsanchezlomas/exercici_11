from django.test import TestCase
from web.calculs import calcular_edat

class CalculadoraTests(TestCase):
    def test_calcul_edat_correcte(self):
        resultat = calcular_edat(2024, 2000)
        esperat = 24
        self.assertEqual(resultat, esperat, f"Error! Esperavem 24 però ha sortit {resultat}")
