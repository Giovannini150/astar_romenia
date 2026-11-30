
# test_mapa.py
# Testes automatizados para os dados do mapa.

import unittest
from mapa import mapa_romenia, heuristica_bucareste


class TestMapa(unittest.TestCase):

    def test_quantidade_de_cidades(self):
        self.assertEqual(len(mapa_romenia), 20)

    def test_cidades_possuem_heuristica(self):
        self.assertEqual(
            set(mapa_romenia.keys()),
            set(heuristica_bucareste.keys())
        )

    def test_todas_as_distancias_sao_positivas(self):
        for cidade, vizinhos in mapa_romenia.items():
            for vizinho, distancia in vizinhos:
                self.assertGreater(distancia, 0)

    def test_conexoes_sao_reciprocas(self):
        for cidade, vizinhos in mapa_romenia.items():
            for vizinho, distancia in vizinhos:
                self.assertIn(
                    (cidade, distancia),
                    mapa_romenia[vizinho]
                )

    def test_bucareste_e_o_destino(self):
        self.assertEqual(heuristica_bucareste['Bucharest'], 0)


if __name__ == '__main__':
    unittest.main()
