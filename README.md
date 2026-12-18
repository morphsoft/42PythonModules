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
| 🛰️ | **9 · Cosmic Data** *(novo)* | Pydantic 2: `BaseModel`, `Field`, conversão automática, `Enum`, `@model_validator`, modelos aninhados | [`Module9/`](Module9) | [abrir guia](https://claude.ai/artifact/4N59ogsM9Yvk9p5g1zaW6R) |
| 💊 | **9 antigo · The Matrix** | ambientes virtuais, `pip`, `requirements.txt`, `pyproject.toml`, `.env` | [`Module9_TheMatrix/`](Module9_TheMatrix) | [abrir guia](https://claude.ai/artifact/3ycRJzPotbfJ13r8hoRwDs) |
| 🌀 | **Projeto A-Maze-ing** | tudo junto: gerador de labirintos, bits, DFS, BFS, pacote pip, menu no terminal | [`A-Maze-ing/`](A-Maze-ing) | [abrir guia](https://claude.ai/artifact/7vJCb3BwDQHgbYepsUof3B) |
| 🔐 | **Projeto Born2beRoot** *(não é Python)* | servidor Debian numa máquina virtual: disco cifrado, SSH, firewall, senhas, `sudo`, script de monitoramento | sem código aqui ([veja abaixo](#born2beroot)) | [abrir guia](https://claude.ai/artifact/VzR5ArDgsiTSNTmDZobnus) |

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

1. Abra o guia do módulo e leia **Antes de começar** (nos guias 5bis, 6bis e 9 novo, leia **A proposta** e **O mapa**).
2. Em cada exercício: leia a ideia, brinque com o brinquedo, abra **Explore o código** e rode passo a passo.
3. Abra o código de verdade na pasta do módulo e rode você mesmo (veja abaixo).
4. Faça os **desafios de defesa** numa cópia do arquivo.
5. Termine com o **quiz**. Errou? A explicação da resposta diz onde revisar.

## Os módulos "bis"

Os bis não são um resumo dos módulos antigos. Cada um **junta dois módulos antigos num projeto
só**, cortando os exercícios repetidos e mudando alguns detalhes.

**5bis · The Codex = Módulo 9 antigo (The Matrix) + Módulo 6 (The Codex)**

- O ex0 e o ex1 são o Matrix reorganizado: o `construct.py` e o `loading.py` ficam juntos no ex0,
  e o `oracle.py` com o `.env` é o ex1. Os textos mudaram para o tema de alquimia, mas as variáveis
  ainda se chamam `MATRIX_MODE` e `ZION_ENDPOINT`, que sobraram do Matrix. O matplotlib e o
  requests saíram.
- O ex2 ao ex4 são o Codex antigo enxuto: ficou um script por ideia (`ft_alembic_0/1`,
  `ft_distillation_0`, `ft_transmutation_0` e os dois `ft_kaboom`), e os outros sete scripts de
  teste saíram.
- O tema é o mesmo. A diferença é a ordem: primeiro o ambiente e as dependências, depois os pacotes.

**6bis · Code Nexus = Módulo 5 (Code Nexus) + Módulo 7 (DataDeck)**

- O ex0 ao ex2 são o Code Nexus antigo (`data_processor`, `data_stream`, `data_pipeline`). A ideia
  é a mesma, mas o PDF novo mudou assinaturas, o "rank" do `output` e as estatísticas. Por isso
  o código não é uma cópia do Módulo 5.
- O ex3 e o ex4 são o DataDeck (fábricas, capacidades e estratégias), apertado em dois pacotes.
  Saíram as famílias Aqua e Heal e a estratégia defensiva.
- O próprio PDF diz que o 6bis pede o 5bis antes, porque usa pacotes e `__init__.py`.

**Em que ordem fazer**

Quem está na grade nova provavelmente faz **0 → 4, depois 5bis, 6bis, 8 (FuncMage) e 9 (Cosmic
Data)**, no lugar dos Módulos 5, 6, 7 e do 9 antigo. Isso é dedução nossa: os PDFs não dizem. Os módulos antigos continuam
aqui pra consulta. Pra estudar, os bis bastam, mas os guias antigos servem de reforço,
principalmente o do [Módulo 7](https://claude.ai/artifact/B2FuyG5BCoacFJWFkoHKWw), que tem mais
exemplos de fábricas e estratégias do que o 6bis.

## O Módulo 9 novo

O **Cosmic Data** tomou o lugar do **The Matrix** como Módulo 9. São projetos sem relação: o novo
ensina a conferir dados com o **Pydantic**, e o antigo ensinava ambiente virtual e `.env`, conteúdo
que agora está no 5bis. O código antigo foi guardado em [`Module9_TheMatrix/`](Module9_TheMatrix).

O Pydantic não vem com o Python, e o PDF exige um ambiente virtual:

```bash
python3 -m venv lab_env && source lab_env/bin/activate
pip install pydantic
python3 Module9/ex0/space_station.py
```

## Born2beRoot

O último projeto da Milestone não é de Python: é montar um servidor Debian dentro de uma máquina
virtual, com regras de segurança. Não tem pasta neste repositório, porque o que se entrega é só um
`signature.txt` com a assinatura do disco da sua máquina, e essa máquina só você pode criar.

O [guia](https://claude.ai/artifact/VzR5ArDgsiTSNTmDZobnus) explica **o motivo** de cada etapa antes
dos comandos: qual problema ela resolve, o que acontece sem ela e como provar na defesa que está
funcionando. Ele tem os comandos da parte obrigatória, um `monitoring.sh` de exemplo, treino do que
o avaliador pede ao vivo, conceitos e quiz.

- Os comandos foram testados num **Debian 13** com disco cifrado. As telas do VirtualBox e o ciclo
  de snapshots não foram testados: treine numa cópia da máquina antes da defesa.
- No Debian 13, o `wall` não chega a quem entrou por SSH. O script do guia resolve isso.
- O bônus muda a divisão do disco. Decida se vai fazer antes de instalar.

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
| ambiente virtual (`venv`), `pip`, `requirements.txt`, `.env` | [Módulo 9 antigo](https://claude.ai/artifact/3ycRJzPotbfJ13r8hoRwDs) · [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| Poetry e `pyproject.toml`, `.env` com `python-dotenv`, `.gitignore` | [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| pacote e `__init__.py`, import absoluto x relativo, por que o import circular explode | [Módulo 5bis](https://claude.ai/artifact/6rNEeqP5tiRSyNb2Ns5vKn) |
| `Protocol` x `ABC`, fábrica abstrata, capacidade como classe separada, padrão Strategy | [Módulo 6bis](https://claude.ai/artifact/KUH3F3jxX8VJ2UeStuj5ec) |
| conferir dados com Pydantic (`BaseModel`, `Field`, `@model_validator`), `Enum`, `datetime` | [Módulo 9](https://claude.ai/artifact/4N59ogsM9Yvk9p5g1zaW6R) |
| bits (`&`, `\|`, `~`), busca em profundidade e em largura, empacotar com pip | [A-Maze-ing](https://claude.ai/artifact/7vJCb3BwDQHgbYepsUof3B) |
| type hints, `mypy`, `flake8` | guias 0 a 8 e 9 antigo (seção **Antes de começar**) · [Módulo 6bis](https://claude.ai/artifact/KUH3F3jxX8VJ2UeStuj5ec) (seções **Rodar** e **Conceitos**) |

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
Module9_TheMatrix/       o Módulo 9 antigo, guardado pra consulta
Module5bis/ Module6bis/  os módulos novos: a árvore do subject fica direto dentro da pasta
A-Maze-ing/              o projeto do gerador de labirintos
pdfs-and-materials/      os geradores de dados que os exercícios usam (os PDFs dos subjects não vão pro repositório)
```
