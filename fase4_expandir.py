# -*- coding: utf-8 -*-
# Fase 4: transformar a expansão em função e usar explorados.

from mapa import mapa_romenia, heuristica_bucareste


def mostrar_fronteira(fronteira):
    """Imprime a fronteira no formato Cidade(f=...)."""
    partes = []
    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')
    print('   fronteira:', ', '.join(partes))


def expandir(no, explorados):
    """Gera os filhos de um nó, ignorando cidades já exploradas."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue

        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        novo_caminho = caminho + [vizinho]
        filhos.append((novo_f, novo_g, vizinho, novo_caminho))

    return filhos


# Prepara a fronteira e o conjunto de cidades já expandidas.
inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()

# Três rodadas demonstrativas; a Fase 5 substituirá este for por while.
for rodada in [1, 2, 3]:
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)

    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')
    fronteira = fronteira + expandir(no, explorados)
    mostrar_fronteira(fronteira)
    print('   explorados:', sorted(explorados))
    print()
