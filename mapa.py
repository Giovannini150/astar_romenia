# -*- coding: utf-8 -*-
"""
mapa.py
Dados do mapa da Romênia e heurística até Bucareste.
"""

# Cada cidade aponta para uma lista de tuplas:
# (cidade vizinha, distância da estrada em quilômetros).
mapa_romenia = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [
        ('Arad', 140),
        ('Oradea', 151),
        ('Fagaras', 99),
        ('Rimnicu Vilcea', 80)
    ],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [
        ('Drobeta', 120),
        ('Rimnicu Vilcea', 146),
        ('Pitesti', 138)
    ],
    'Rimnicu Vilcea': [
        ('Sibiu', 80),
        ('Craiova', 146),
        ('Pitesti', 97)
    ],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [
        ('Rimnicu Vilcea', 97),
        ('Craiova', 138),
        ('Bucharest', 101)
    ],
    'Bucharest': [
        ('Fagaras', 211),
        ('Pitesti', 101),
        ('Giurgiu', 90),
        ('Urziceni', 85)
    ],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [
        ('Bucharest', 85),
        ('Vaslui', 142),
        ('Hirsova', 98)
    ],
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    'Eforie': [('Hirsova', 86)],
    'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    'Neamt': [('Iasi', 87)]
}

# Distância em linha reta estimada de cada cidade até Bucareste.
heuristica_bucareste = {
    'Arad': 366,
    'Bucharest': 0,
    'Craiova': 160,
    'Drobeta': 242,
    'Eforie': 161,
    'Fagaras': 176,
    'Giurgiu': 77,
    'Hirsova': 151,
    'Iasi': 226,
    'Lugoj': 244,
    'Mehadia': 241,
    'Neamt': 234,
    'Oradea': 380,
    'Pitesti': 100,
    'Rimnicu Vilcea': 193,
    'Sibiu': 253,
    'Timisoara': 329,
    'Urziceni': 80,
    'Vaslui': 199,
    'Zerind': 374
}


def resumo_mapa():
    """Mostra a quantidade de cidades e estradas do mapa."""
    total_cidades = len(mapa_romenia)
    total_estradas = sum(len(vizinhos) for vizinhos in mapa_romenia.values()) // 2

    print('===== RESUMO DO MAPA DA ROMÊNIA =====')
    print(f'Total de cidades: {total_cidades}')
    print(f'Total de estradas: {total_estradas}')
    print('Destino da heurística: Bucharest')


if __name__ == '__main__':
    resumo_mapa()
