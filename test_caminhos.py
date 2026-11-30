import unittest
from fase2_caminhos import custo_da_estrada, custo_do_caminho


class TestCaminhos(unittest.TestCase):

    def test_custo_de_estrada(self):
        self.assertEqual(custo_da_estrada("Arad", "Sibiu"), 140)

    def test_custo_de_caminho(self):
        caminho = ["Arad", "Sibiu", "Fagaras"]
        self.assertEqual(custo_do_caminho(caminho), 239)


if __name__ == "__main__":
    unittest.main()