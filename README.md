# Python Modules · 42 São Paulo

Os exercícios dos módulos de Python da 42 e o projeto **A-Maze-ing**, com um **guia interativo
para cada módulo**. Os guias foram feitos para quem está começando em Python agora: cada um explica
o módulo do zero, com comparações do dia a dia, o código de verdade rodando passo a passo, cards
de conceitos, desafios no estilo da defesa e um quiz.

> **Os links dos guias são privados.** Se o link não abrir para você, peça acesso a quem mantém
> o repositório: cada guia é compartilhado pelo menu **Share** da própria página.

## Os guias

| | Módulo | O que você aprende | Código | Guia |
|---|---|---|---|---|
| 🌰 | **0 · Growing Code** | o começo de tudo: `print`, `input`, variáveis, tipos, `if`, `for`/`while`, funções, recursão | [`Module0/`](Module0) | [abrir guia](https://claude.ai/artifact/JRBTx1W62hz3hzwnqaJ1mF) |
| 🌱 | **1 · Code Cultivation** | classes, objetos, `__init__`, `self`, atributos, métodos, encapsulamento, herança | [`Module1/`](Module1) | [abrir guia](https://claude.ai/artifact/SUzsLN9ta1LYxa6xf1ijMa) |
| 🛡️ | **2 · Garden Guardian** | erros e exceções: `try`, `except`, `raise`, `finally`, exceções próprias | [`Module2/`](Module2) | [abrir guia](https://claude.ai/artifact/C1igDihpqYRxEegGJnbsuD) |
| 🎮 | **3 · Data Quest** | `sys.argv`, listas, tuplas, sets, dicionários, generators, comprehensions | [`Module3/`](Module3) | [abrir guia](https://claude.ai/artifact/JSpG1FE1VSFJHtSGm3besu) |
| 📜 | **4 · Data Archivist** | arquivos: `open`, `with`, modos `r`/`w`/`a`, `stdin`, `stdout`, `stderr` | [`Module4/`](Module4) | [abrir guia](https://claude.ai/artifact/MBtaDNZDnLpjCU7bo93jQq) |
| 🔌 | **5 · Code Nexus** | classes abstratas (`abc`), sobrescrita de métodos, polimorfismo, `Protocol` | [`Module5/`](Module5) | [abrir guia](https://claude.ai/artifact/Y5wVTbY1JYgvxJ2CUZ4c4a) |
| 🧪 | **5bis · The Codex** *(novo)* | ambiente virtual, `pip` x Poetry, `.env`, pacotes, `__init__.py`, import absoluto e relativo, import circular | [`Module5bis/`](Module5bis) | [abrir guia](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| ⚗️ | **6 · The Codex** | `import`, pacotes, `__init__.py`, import absoluto e relativo, import circular | [`Module6/`](Module6) | [abrir guia](https://claude.ai/artifact/FddrBtz9LsPe8YzEMyd5Zi) |
| 🤖 | **6bis · Code Nexus** *(novo)* | classes abstratas, polimorfismo, `Protocol`, fábrica abstrata, capacidades, padrão estratégia | [`Module6bis/`](Module6bis) | [abrir guia](https://claude.ai/artifact/KUH3F3jxX8VJ2UeStuj5ec) |
| 🐉 | **7 · DataDeck** | padrões de projeto: Factory, Capabilities e Strategy com classes abstratas | [`Module7/`](Module7) | [abrir guia](https://claude.ai/artifact/B2FuyG5BCoacFJWFkoHKWw) |
| 🧙 | **8 · FuncMage** | `lambda`, `map`/`filter`, funções de ordem superior, closures, `functools`, decorators | [`Module8/`](Module8) | [abrir guia](https://claude.ai/artifact/LWEvNFnJ8oEZiPqx6pem7Z) |
| 💊 | **9 · The Matrix** | ambientes virtuais, `pip`, `requirements.txt`, `pyproject.toml`, `.env` | [`Module9/`](Module9) | [abrir guia](https://claude.ai/artifact/3ycRJzPotbfJ13r8hoRwDs) |
| 🌀 | **Projeto A-Maze-ing** | tudo junto: gerador de labirintos, bits, DFS, BFS, pacote pip, menu no terminal | [`A-Maze-ing/`](A-Maze-ing) | [abrir guia](https://claude.ai/artifact/7vJCb3BwDQHgbYepsUof3B) |

### O que tem em cada guia

- **Uma seção por exercício**, com a ideia principal explicada com uma comparação do dia a dia e um
  brinquedo interativo pra testar a ideia.
- **Explore o código**: o programa de verdade, gravado linha por linha. Você clica num trecho e vê
  a explicação, ou executa passo a passo vendo as variáveis mudarem e o terminal imprimindo.
- **O Python do módulo**: cards de conceitos. Cada card abre uma explicação com calma: em uma frase,
  uma comparação, um exemplo, onde aparece no código e o erro mais comum.
- **Regras do PDF e onde elas moram**: cada regra do subject ligada ao arquivo que a cumpre.
- **Desafios de defesa**: mudanças pequenas no estilo da avaliação, com dica escondida.
- **Quiz** no fim, com a explicação de cada resposta.

## Por onde começar

Siga a ordem dos módulos, começando pelo **Módulo 0**: cada um usa o que veio antes.

> **Os módulos "bis" são as versões novas do currículo.** O **5bis** junta o que antes estava nos
> Módulos 6 e 9 (ambiente, dependências, `.env` e pacotes). O **6bis** junta o que antes estava nos
> Módulos 5 e 7 (classes abstratas, Factory e Strategy). Se a sua grade já tem os bis, faça
> 0 → 4, depois 5bis, 6bis e 8. Os módulos antigos continuam aqui pra consulta.

1. Abra o guia do módulo e leia **Antes de começar**.
2. Em cada exercício: leia a ideia, brinque com o brinquedo, abra **Explore o código** e rode passo a passo.
3. Abra o código de verdade na pasta do módulo e rode você mesmo (veja abaixo).
4. Faça os **desafios de defesa** numa cópia do arquivo.
5. Termine com o **quiz**. Errou? A explicação da resposta diz onde revisar.

## Dicionário: onde aprender cada coisa

| Quero entender… | Guia |
|---|---|
| `print`, `input`, variável, tipos (`int`, `str`), `if`/`elif`/`else` | [Módulo 0](https://claude.ai/artifact/JRBTx1W62hz3hzwnqaJ1mF) |
| repetir com `for` e `while`, função (`def`), recursão | [Módulo 0](https://claude.ai/artifact/JRBTx1W62hz3hzwnqaJ1mF) |
| classe, objeto, `self`, `__init__`, herança, `@classmethod`, `@staticmethod` | [Módulo 1](https://claude.ai/artifact/SUzsLN9ta1LYxa6xf1ijMa) |
| `try` / `except` / `finally`, `raise`, criar a minha própria exceção | [Módulo 2](https://claude.ai/artifact/C1igDihpqYRxEegGJnbsuD) |
| argumentos da linha de comando (`sys.argv`), `input()` | [Módulo 3](https://claude.ai/artifact/JSpG1FE1VSFJHtSGm3besu) |
| lista, tupla, set, dicionário, generator (`yield`), comprehension | [Módulo 3](https://claude.ai/artifact/JSpG1FE1VSFJHtSGm3besu) |
| ler e escrever arquivos, `with open`, `stdout` x `stderr` | [Módulo 4](https://claude.ai/artifact/MBtaDNZDnLpjCU7bo93jQq) |
| classe abstrata (`ABC`, `@abstractmethod`), polimorfismo, duck typing | [Módulo 5](https://claude.ai/artifact/Y5wVTbY1JYgvxJ2CUZ4c4a) |
| `import`, pacote, `__init__.py`, `from . import`, import circular | [Módulo 6](https://claude.ai/artifact/FddrBtz9LsPe8YzEMyd5Zi) |
| padrão Factory, padrão Strategy, `isinstance` | [Módulo 7](https://claude.ai/artifact/B2FuyG5BCoacFJWFkoHKWw) |
| `lambda`, `map`, `filter`, `sorted(key=...)`, closure, `nonlocal` | [Módulo 8](https://claude.ai/artifact/LWEvNFnJ8oEZiPqx6pem7Z) |
| decorator (`@`), `functools` (`reduce`, `partial`, `lru_cache`, `wraps`) | [Módulo 8](https://claude.ai/artifact/LWEvNFnJ8oEZiPqx6pem7Z) |
| ambiente virtual (`venv`), `pip`, `requirements.txt`, `.env` | [Módulo 9](https://claude.ai/artifact/3ycRJzPotbfJ13r8hoRwDs) · [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| Poetry e `pyproject.toml`, `.env` com `python-dotenv`, `.gitignore` | [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| pacote e `__init__.py`, import absoluto x relativo, por que o import circular explode | [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| `Protocol` x `ABC`, fábrica abstrata, capacidade como classe separada, padrão Strategy | [Módulo 6bis](https://claude.ai/artifact/KUH3F3jxX8VJ2UeStuj5ec) |
| bits (`&`, `\|`, `~`), busca em profundidade e em largura, empacotar com pip | [A-Maze-ing](https://claude.ai/artifact/7vJCb3BwDQHgbYepsUof3B) |
| type hints, `mypy`, `flake8` | todos (seção **Antes de começar** de qualquer guia) |

## Regras que valem para todos os módulos

- Python **3.10** ou mais novo.
- O código segue o padrão **flake8**.
- **Type hints** em todas as funções e métodos, conferidos com **mypy**.
- O programa **nunca quebra** com traceback: os erros são tratados e viram mensagens.
- Só vale usar o que o exercício autoriza (seção **Authorized** de cada exercício no PDF).
- Pastas e arquivos com o nome exato que o PDF pede.

## Como rodar e conferir

```bash
python3 Module2/ex0/ft_first_exception.py       # rodar um exercício
python3 -m flake8 Module2                       # estilo
cd Module2/ex0 && python3 -m mypy . --disallow-untyped-defs --check-untyped-defs   # tipos
```

Os exercícios com argumentos ou com entrada pelo teclado estão explicados no guia de cada módulo.
O A-Maze-ing tem os próprios comandos (`make run`, `make test`, `make tester`): veja o
[README dele](A-Maze-ing/README.md).

## Estrutura

```
Module0/ … Module9/      os exercícios (ex0/, ex1/, … dentro de cada módulo)
Module5bis/ Module6bis/  os módulos novos: a árvore do subject fica direto dentro da pasta
A-Maze-ing/              o projeto do gerador de labirintos
pdfs-and-materials/      os geradores de dados que os exercícios usam (os PDFs dos subjects não vão pro repositório)
```
