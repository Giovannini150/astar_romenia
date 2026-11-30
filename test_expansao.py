import unittest
from fase4_expandir import expandir
from mapa import heuristica_bucareste


class TestExpansao(unittest.TestCase):

    def test_expansao_de_arad(self):
        no = (366, 0, "Arad", ["Arad"])
        filhos = expandir(no, set())

        cidades = [filho[2] for filho in filhos]

        self.assertIn("Sibiu", cidades)
        self.assertIn("Timisoara", cidades)
        self.assertIn("Zerind", cidades)

    def test_cidades_exploradas_sao_ignoradas(self):
        no = (366, 0, "Arad", ["Arad"])
        filhos = expandir(no, {"Sibiu"})

        cidades = [filho[2] for filho in filhos]

        self.assertNotIn("Sibiu", cidades)

    def test_caminhos_nao_repetem_cidades(self):
        no = (366, 0, "Arad", ["Arad"])
        filhos = expandir(no, set())

        for filho in filhos:
            caminho = filho[3]
            self.assertEqual(len(caminho), len(set(caminho)))

    def test_valor_f_e_calculado(self):
        no = (366, 0, "Arad", ["Arad"])
        filhos = expandir(no, set())

        for f, g, cidade, caminho in filhos:
            self.assertEqual(f, g + heuristica_bucareste[cidade])


if __name__ == "__main__":
    unittest.main()