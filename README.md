# astar_romenia

Implementação didática do algoritmo A* para encontrar caminhos no mapa da Romênia, usando Arad como origem e Bucareste como destino.

## Objetivo

Aplicar a função de avaliação:

`f(n) = g(n) + h(n)`

- `g(n)`: custo real percorrido desde a origem.
- `h(n)`: estimativa em linha reta até Bucareste.
- `f(n)`: estimativa do custo total passando pelo nó.

## Como executar

Com Python instalado, abra o terminal nesta pasta e execute:

```powershell
python a_estrela.py
```

## Resultado esperado

- Caminho: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
- Custo: 418 km
- Quantidade de estradas: 4

## Organização dos arquivos

| Arquivo | Conteúdo |
|---|---|
| `mapa.py` | Mapa e heurística |
| `fase1_explorar.py` | Exploração dos dados |
| `fase2_caminhos.py` | Cálculo dos custos e f(n) |
| `fase3_fronteira.py` | Nó e fronteira |
| `fase4_expandir.py` | Expansão e cidades exploradas |
| `fase5_busca.py` | Laço principal do A* |
| `a_estrela.py` | Programa completo |

## Executar as fases

```powershell
python mapa.py
python fase1_explorar.py
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
python fase5_busca.py
python a_estrela.py
```
