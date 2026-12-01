"""Testes do cálculo de quantitativos (não dependem da interface gráfica).

Os valores esperados foram obtidos com o protótipo original (arquivo único),
garantindo que a modularização não alterou os resultados.
"""

import unittest

from sysinfra.calculo import calcular_quantitativos, resumo_por_bitola
from sysinfra.modelos import Estaca


def estaca_helice_50():
    e = Estaca("P1", "Hélice Contínua", "3", "50", "12", "8", "3", "1")
    e.add_longitudinal("6", "16.0")
    e.set_transversal("Helicoidal", "6.3", "20")
    e.set_n4("3", "2", "1.5", "12.5")
    e.set_n5("2", "1.5", "12.5")
    return e


def estaca_helice_80_anelar():
    e = Estaca("P2", "Hélice Contínua", "2", "80", "15", "15", "3", "0.5")
    e.add_longitudinal("8", "20.0")
    e.set_transversal("Anelar", "8.0", "15")
    e.set_enrijecedor("12.5", "2")
    return e


def estaca_raiz_20():
    e = Estaca("R1", "Raiz", "", "20", "10", "10", "3")
    e.add_longitudinal("5", "16.0")
    e.set_transversal("Anelar", "6.3", "20")
    return e


class TestEstaca(unittest.TestCase):
    def test_conversoes_de_unidade(self):
        e = estaca_helice_50()
        self.assertAlmostEqual(e.d_fuste, 0.50)
        self.assertAlmostEqual(e.cobrimento, 0.03)
        self.assertAlmostEqual(e.d_arm, 0.44)

    def test_quantidade_vazia_vale_um(self):
        self.assertEqual(estaca_raiz_20().qtd, 1)

    def test_campos_vazios_nao_criam_armadura(self):
        e = Estaca("X", "Raiz", "1", "20", "10", "10", "3")
        e.add_longitudinal("", "")
        e.set_transversal("Anelar", "", "")
        e.set_n4("", "", "", "")
        self.assertEqual(e.longitudinal, [])
        self.assertIsNone(e.transversal)
        self.assertIsNone(e.n4)


class TestCalcularQuantitativos(unittest.TestCase):
    def assertResumo(self, obtido, esperado):
        self.assertEqual(set(obtido), set(esperado))
        for bitola, peso in esperado.items():
            self.assertAlmostEqual(obtido[bitola], peso, places=6, msg=f"bitola {bitola}")

    def test_helice_com_n4_e_n5(self):
        self.assertResumo(calcular_quantitativos(estaca_helice_50()), {
            16.0: 281.1996, 6.3: 45.16909880694967, 12.5: 38.1348,
        })

    def test_helice_anelar_com_enrijecedor(self):
        self.assertResumo(calcular_quantitativos(estaca_helice_80_anelar()), {
            20.0: 672.7248, 8.0: 215.0262653184661, 12.5: 41.762664739289924,
        })

    def test_raiz(self):
        self.assertResumo(calcular_quantitativos(estaca_raiz_20()), {
            16.0: 86.79, 6.3: 7.691628439248858,
        })

    def test_resumo_por_bitola_soma_estacas(self):
        estacas = [estaca_helice_50(), estaca_raiz_20()]
        resumo = resumo_por_bitola(estacas)
        self.assertAlmostEqual(resumo[16.0], 281.1996 + 86.79)
        self.assertAlmostEqual(resumo[6.3], 45.16909880694967 + 7.691628439248858)


if __name__ == "__main__":
    unittest.main()
