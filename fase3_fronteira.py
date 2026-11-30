# -*- coding: utf-8 -*-
# Fase 3: representar o nó de busca e montar a fronteira manualmente.

from mapa import mapa_romenia, heuristica_bucareste

# Um nó tem quatro posições: (f, g, cidade, caminho).
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)

# Retira o primeiro nó da fronteira.
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no

print()
print('Nó retirado:', no)
print(' f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
      '| caminho =', caminho)
print('Fronteira agora:', fronteira)

# Gera os filhos da cidade retirada.
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print(' ', item)

# Ordena pelo valor f, que fica na posição 0 da tupla.
fronteira.sort(key=lambda no: no[0])

print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)

proximo = fronteira.pop(0)
print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])
