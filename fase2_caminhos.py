# -*- coding: utf-8 -*-
# Fase 2: funções, custo de caminho e valores g, h e f.

from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    """Retorna o custo da estrada ou None quando não existe ligação direta."""
    if origem not in mapa_romenia:
        return None

    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    """Soma o custo de todas as estradas consecutivas de um caminho."""
    if len(caminho) < 1:
        return 0

    total = 0
    for i in range(len(caminho) - 1):
        custo = custo_da_estrada(caminho[i], caminho[i + 1])
        if custo is None:
            raise ValueError(
                f'Não existe estrada entre {caminho[i]} e {caminho[i + 1]}.'
            )
        total += custo

    return total


def mostrar_g_h_f(caminho):
    """Mostra g(n), h(n) e f(n) para cada cidade do caminho."""
    print(f' {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')

    for i, cidade in enumerate(caminho):
        if cidade not in heuristica_bucareste:
            raise ValueError(f'Cidade sem heurística cadastrada: {cidade}')

        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f' {cidade:<15} {g:>5} {h:>5} {f:>5}')


def main():
    print('Arad -> Sibiu custa', custo_da_estrada('Arad', 'Sibiu'), 'km')
    print('Arad -> Bucharest custa', custo_da_estrada('Arad', 'Bucharest'),
          '(não existe estrada direta)')

    por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
    por_pitesti = [
        'Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest'
    ]

    print()
    print('Caminho por Fagaras:', ' -> '.join(por_fagaras))
    print('   custo =', custo_do_caminho(por_fagaras), 'km')
    print('Caminho por Pitesti:', ' -> '.join(por_pitesti))
    print('   custo =', custo_do_caminho(por_pitesti), 'km')

    print()
    print('Valores ao longo do caminho por Fagaras:')
    mostrar_g_h_f(por_fagaras)

    print()
    print('Valores ao longo do caminho por Pitesti:')
    mostrar_g_h_f(por_pitesti)


if __name__ == '__main__':
    main()
