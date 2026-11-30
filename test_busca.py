
import unittest
from fase5_busca import busca_a_estrela


class TestBuscaAEstrela(unittest.TestCase):

    def test_encontra_caminho_para_bucareste(self):
        caminho, custo = busca_a_estrela("Arad", "Bucharest")

        self.assertIsNotNone(caminho)
        self.assertEqual(caminho[0], "Arad")
        self.assertEqual(caminho[-1], "Bucharest")

    def test_custo_do_caminho(self):
        caminho, custo = busca_a_estrela("Arad", "Bucharest")

        self.assertEqual(custo, 418)

    def test_inicio_igual_ao_destino(self):
        caminho, custo = busca_a_estrela("Arad", "Arad")

        self.assertEqual(caminho, ["Arad"])
        self.assertEqual(custo, 0)

    def test_cidade_inexistente(self):
        with self.assertRaises(ValueError):
            busca_a_estrela("CidadeInexistente", "Bucharest")

    def test_destino_inexistente(self):
        with self.assertRaises(ValueError):
            busca_a_estrela("Arad", "CidadeInexistente")


if __name__ == "__main__":
    unittest.main()
