"""Testes da exportação do relatório .TXT."""

import os
import tempfile
import unittest

from sysinfra.relatorio import gerar_relatorio_txt, nome_sugerido_relatorio
from tests.test_quantitativos import estaca_helice_50, estaca_raiz_20


class TestRelatorioTxt(unittest.TestCase):
    def test_gera_arquivo_com_secoes_principais(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "relatorio.txt")
            total_estacas, total_peso = gerar_relatorio_txt([estaca_helice_50(), estaca_raiz_20()], caminho)

            with open(caminho, encoding="utf-8") as f:
                texto = f.read()

        self.assertEqual(total_estacas, 2)
        self.assertAlmostEqual(total_peso, 281.1996 + 45.16909880694967 + 38.1348 + 86.79 + 7.691628439248858)
        for trecho in (
            "RELATÓRIO TÉCNICO DE FUNDAÇÕES PROFUNDAS",
            "QUANTITATIVO DE AÇO POR BITOLA",
            "ESTACA 1: P1",
            "ESTACA 2: R1",
            "RECOMENDAÇÕES TÉCNICAS",
            "FIM DO RELATÓRIO",
        ):
            self.assertIn(trecho, texto)

    def test_linhas_da_caixa_tem_largura_fixa(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "r.txt")
            gerar_relatorio_txt([estaca_helice_50()], caminho)
            with open(caminho, encoding="utf-8") as f:
                linhas = [l.rstrip("\n") for l in f if l.startswith("│")]
        self.assertTrue(linhas)
        self.assertTrue(all(len(l) == 100 for l in linhas))

    def test_nome_sugerido(self):
        nome = nome_sugerido_relatorio()
        self.assertTrue(nome.startswith("Relatorio_Tecnico_SysInfra_"))
        self.assertTrue(nome.endswith(".txt"))


if __name__ == "__main__":
    unittest.main()
