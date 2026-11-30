
# Busca A* - Mapa da Romênia

Projeto acadêmico desenvolvido em Python para demonstrar o funcionamento do algoritmo de busca A* (A-Star).

## Objetivo

Encontrar o caminho de menor custo entre duas cidades do mapa da Romênia utilizando:

- Algoritmo A*;
- Função heurística;
- Controle de fronteira;
- Controle de cidades exploradas;
- Cálculo de custos dos caminhos.

## Tecnologias utilizadas

- Python
- Git
- GitHub
- Visual Studio Code

## Estrutura do projeto

| Arquivo | Descrição |
|---|---|
| `mapa.py` | Grafo e heurística das cidades |
| `fase1_explorar.py` | Exploração inicial |
| `fase2_caminhos.py` | Cálculo dos custos dos caminhos |
| `fase3_fronteira.py` | Gerenciamento da fronteira |
| `fase4_expandir.py` | Expansão dos nós |
| `fase5_busca.py` | Implementação da busca A* |
| `a_estrela.py` | Programa completo com métricas e parâmetros |
| `test_mapa.py` | Testes automatizados do mapa |
| `test_caminhos.py` | Testes dos custos dos caminhos |
| `test_expansao.py` | Testes da expansão |
| `test_busca.py` | Testes do algoritmo A* |

## Como executar

Certifique-se de ter o Python instalado.

Clone o repositório:

```bash
git clone https://github.com/Giovannini150/astar_romenia.git
```

Entre na pasta:

```bash
cd astar_romenia
```

Execute o programa:

```bash
python a_estrela.py
```

## Personalizando a busca

É possível escolher a cidade de origem e o destino:

```bash
python a_estrela.py --origem Timisoara
```

```bash
python a_estrela.py --origem Arad --destino Sibiu
```

Para consultar as opções:

```bash
python a_estrela.py --help
```

## Executando os testes

Para executar todos os testes automatizados:

```bash
python -m unittest discover -v
```

Também é possível executar cada conjunto separadamente:

```bash
python -m unittest test_mapa -v
python -m unittest test_caminhos -v
python -m unittest test_expansao -v
python -m unittest test_busca -v
```

## Resultado esperado

Na busca de Arad até Bucharest, o algoritmo encontra:

**Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest**

- Custo total: 418 km
- Quantidade de estradas: 4

## Métricas

O programa apresenta informações sobre:

- Iterações realizadas;
- Nós expandidos;
- Nós gerados;
- Cidades exploradas;
- Quantidade de passos;
- Custo total do caminho.

## Fórmula do algoritmo

`f(n) = g(n) + h(n)`

- `g(n)`: custo real do caminho percorrido.
- `h(n)`: estimativa do custo restante.
- `f(n)`: custo estimado total.

## Autor

Miguel Ricardo Giovannini

Estudante de Análise e Desenvolvimento de Sistemas - FATEC Araraquara.
