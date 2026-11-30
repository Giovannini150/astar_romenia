
# -*- coding: utf-8 -*-
# Fase 4: expansão de nós e controle de cidades exploradas.

from mapa import mapa_romenia, heuristica_bucareste


def mostrar_fronteira(fronteira):
    """Imprime a fronteira organizada pelo valor de f(n)."""

    fronteira_ordenada = sorted(fronteira, key=lambda no: no[0])

    partes = []

    for f, g, cidade, caminho in fronteira_ordenada:
        partes.append(f'{cidade}(f={f})')

    print('   fronteira:', ', '.join(partes))


def expandir(no, explorados):
    """Gera os filhos de um nó, ignorando cidades exploradas ou repetidas."""

    if not isinstance(no, tuple) or len(no) != 4:
        raise ValueError("O nó deve conter (f, g, cidade, caminho).")

    f_atual, g_atual, cidade_atual, caminho = no

    if cidade_atual not in mapa_romenia:
        raise ValueError(f"Cidade desconhecida: {cidade_atual}")

    if not isinstance(explorados, set):
        raise TypeError("Explorados deve ser um conjunto (set).")

    filhos = []

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:

        if vizinho in explorados:
            continue

        if vizinho in caminho:
            continue

        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        novo_caminho = caminho + [vizinho]

        filhos.append((
            novo_f,
            novo_g,
            vizinho,
            novo_caminho
        ))

    return filhos


# Preparação da fronteira.
inicio = 'Arad'

fronteira = [
    (heuristica_bucareste[inicio], 0, inicio, [inicio])
]

explorados = set()

# Três rodadas demonstrativas.
for rodada in range(1, 4):

    if not fronteira:
        print("Fronteira vazia. Busca encerrada.")
        break

    fronteira.sort(key=lambda no: no[0])

    no = fronteira.pop(0)
    cidade = no[2]

    explorados.add(cidade)

    print(
        f'Rodada {rodada}: expandindo {cidade} '
        f'(f={no[0]}, g={no[1]})'
    )

    novos_filhos = expandir(no, explorados)

    fronteira.extend(novos_filhos)

    mostrar_fronteira(fronteira)

    print('   explorados:', sorted(explorados))
    print()
