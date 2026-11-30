
# -*- coding: utf-8 -*-
# Fase 2: funções, custo de caminho e valores g, h e f.

from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    """Retorna o custo da estrada ou None se não existir ligação."""

    if origem not in mapa_romenia:
        raise ValueError(f"Cidade de origem desconhecida: {origem}")

    if destino not in mapa_romenia:
        raise ValueError(f"Cidade de destino desconhecida: {destino}")

    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo

    return None


def custo_do_caminho(caminho):
    """Soma o custo das estradas consecutivas de um caminho."""

    if not isinstance(caminho, (list, tuple)):
        raise TypeError("O caminho deve ser uma lista ou tupla.")

    if len(caminho) == 0:
        return 0

    total = 0

    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]

        custo = custo_da_estrada(origem, destino)

        if custo is None:
            raise ValueError(
                f"Não existe estrada entre {origem} e {destino}."
            )

        total += custo

    return total


def mostrar_g_h_f(caminho):
    """Mostra os valores g(n), h(n) e f(n) de cada cidade."""

    print(f' {"Cidade":<18} {"g(n)":>6} {"h(n)":>6} {"f(n)":>6}')

    for i, cidade in enumerate(caminho):
        if cidade not in heuristica_bucareste:
            raise ValueError(f"Cidade sem heurística cadastrada: {cidade}")

        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h

        print(f' {cidade:<18} {g:>6} {h:>6} {f:>6}')


def main():
    print('Arad -> Sibiu custa', custo_da_estrada('Arad', 'Sibiu'), 'km')

    print(
        'Arad -> Bucharest custa',
        custo_da_estrada('Arad', 'Bucharest'),
        '(não existe estrada direta)'
    )

    por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']

    por_pitesti = [
        'Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest'
    ]

    print()
    print('Caminho por Fagaras:', ' -> '.join(por_fagaras))
    print('Custo =', custo_do_caminho(por_fagaras), 'km')

    print('Caminho por Pitesti:', ' -> '.join(por_pitesti))
    print('Custo =', custo_do_caminho(por_pitesti), 'km')

    print()
    print('Valores ao longo do caminho por Fagaras:')
    mostrar_g_h_f(por_fagaras)

    print()
    print('Valores ao longo do caminho por Pitesti:')
    mostrar_g_h_f(por_pitesti)


if __name__ == '__main__':
    main()
