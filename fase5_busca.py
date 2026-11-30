# -*- coding: utf-8 -*-
# Fase 5: algoritmo A* com laço while.

from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(inicio, objetivo):
    """Retorna (caminho, custo) ou (None, infinito) se não houver rota."""
    if inicio not in mapa_romenia:
        raise ValueError(f'Cidade de origem desconhecida: {inicio}')
    if objetivo not in mapa_romenia:
        raise ValueError(f'Cidade de destino desconhecida: {objetivo}')

    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # O objetivo é testado quando o nó sai da fronteira.
        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

    return None, float('inf')


def main():
    caminho, custo = busca_a_estrela('Arad', 'Bucharest')

    if caminho:
        print('Caminho:', ' -> '.join(caminho))
        print('Custo :', custo, 'km')
        print('Passos:', len(caminho) - 1, 'estradas')
    else:
        print('Nenhum caminho encontrado.')


if __name__ == '__main__':
    main()
