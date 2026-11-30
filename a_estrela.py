
# -*- coding: utf-8 -*-
"""
Fase 6: programa completo da busca A* com métricas
e parâmetros de execução pelo terminal.
"""

import argparse

from mapa import mapa_romenia, heuristica_bucareste


def resumo_fronteira(fronteira):
    """Devolve as cidades da fronteira e seus valores f."""
    return ', '.join(
        f'{cidade}({f})' for f, g, cidade, caminho in fronteira
    )


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Executa A* e retorna caminho, custo e métricas."""

    if inicio not in grafo:
        raise ValueError(f'Cidade de origem desconhecida: {inicio}')

    if objetivo not in grafo:
        raise ValueError(f'Cidade de destino desconhecida: {objetivo}')

    if inicio not in heuristica or objetivo not in heuristica:
        raise ValueError('Heurística não cadastrada para uma das cidades.')

    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()

    iteracoes = 0
    nos_expandidos = 0
    nos_gerados = 0

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    while fronteira:
        iteracoes += 1
        fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            metricas = {
                'iteracoes': iteracoes,
                'nos_expandidos': nos_expandidos,
                'nos_gerados': nos_gerados,
                'cidades_exploradas': len(explorados),
                'passos': len(caminho) - 1
            }
            return caminho, g_atual, metricas

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)
        nos_expandidos += 1

        if mostrar:
            print(
                f'{iteracoes}. Expandindo: {cidade_atual} | '
                f'g(n)={g_atual}, h(n)={heuristica[cidade_atual]} '
                f'-> f(n)={f_atual}'
            )

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )
                nos_gerados += 1

        if mostrar:
            print('   fronteira:', resumo_fronteira(fronteira))

    metricas = {
        'iteracoes': iteracoes,
        'nos_expandidos': nos_expandidos,
        'nos_gerados': nos_gerados,
        'cidades_exploradas': len(explorados),
        'passos': 0
    }

    return None, float('inf'), metricas


def main():
    parser = argparse.ArgumentParser(
        description='Busca de caminhos utilizando o algoritmo A*.'
    )

    parser.add_argument(
        '--origem',
        default='Arad',
        help='Cidade inicial da busca (padrão: Arad).'
    )

    parser.add_argument(
        '--destino',
        default='Bucharest',
        help='Cidade de destino (padrão: Bucharest).'
    )

    args = parser.parse_args()

    # A heurística disponível no projeto é específica para Bucharest.
    # Para outros destinos, h(n)=0 garante uma busca de custo uniforme.
    if args.destino == 'Bucharest':
        heuristica = heuristica_bucareste
    else:
        heuristica = {cidade: 0 for cidade in mapa_romenia}

        print(
            'Aviso: destino diferente de Bucharest. '
            'Será utilizada heurística zero.'
        )

    try:
        caminho, custo, metricas = busca_a_estrela(
            args.origem,
            args.destino,
            mapa_romenia,
            heuristica
        )
    except ValueError as erro:
        parser.error(str(erro))

    print()
    print('--- Resultado ---')

    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km')
    else:
        print('Não foi possível encontrar um caminho.')

    print()
    print('--- Métricas da busca ---')
    print('Iterações:', metricas['iteracoes'])
    print('Nós expandidos:', metricas['nos_expandidos'])
    print('Nós gerados:', metricas['nos_gerados'])
    print('Cidades exploradas:', metricas['cidades_exploradas'])
    print('Passos:', metricas['passos'])

    if args.origem == 'Arad' and args.destino == 'Bucharest':
        if caminho and custo == 418 and len(caminho) - 1 == 4:
            print()
            print('Conferido: resultado esperado de 418 km e 4 passos.')

    if args.destino == 'Bucharest':
        print()
        print('--- Outras origens (sem rastreamento) ---')

        for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
            caminho, custo, metricas = busca_a_estrela(
                origem,
                'Bucharest',
                mapa_romenia,
                heuristica_bucareste,
                mostrar=False
            )

            if caminho:
                print(
                    f'{origem:<10} {custo:>4} km | '
                    f'{metricas["nos_expandidos"]} nós expandidos'
                )
            else:
                print(f'{origem:<10} Não há caminho até Bucharest.')


if __name__ == '__main__':
    main()
