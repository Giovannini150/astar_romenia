# -*- coding: utf-8 -*-
# Fase 1: explorar os dados do mapa.

from mapa import mapa_romenia, heuristica_bucareste

print('Total de cidades:', len(mapa_romenia))
print()

print("Estradas que saem de Arad:")
estradas_arad = mapa_romenia['Arad']
print(estradas_arad)

primeira_estrada = estradas_arad[0]
print('Primeiro vizinho:', primeira_estrada[0])
print('Distância:', primeira_estrada[1], 'km')
print()

print('Todas as cidades e suas conexões:')
for cidade in mapa_romenia:
    print(f'{cidade}:')
    for vizinho, custo in mapa_romenia[cidade]:
        print(f'  -> {vizinho}: {custo} km')
print()

print('Heurística das cidades vizinhas de Arad:')
for vizinho, custo in mapa_romenia['Arad']:
    print(f'{vizinho}: {heuristica_bucareste[vizinho]} km até Bucharest')
