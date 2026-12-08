## 1. Sobre o projeto

O Adaptive Storage Engine Challenge é um projeto desenvolvido para implementar um motor de armazenamento persistente em Python.

O sistema recebe operações de armazenamento por meio de um arquivo de workload, executa operações de inserção (PUT), consulta (GET) e exclusão (DELETE) e registra os resultados em um arquivo de saída.

## 2. Integrantes

- Integrante 1: Carlos Henrique Fernandes Aires
- Integrante 2: Flavio de souza martins dos santos
- Integrante 3: Elyda Rodrigues de Oliveira

## 3. Linguagem e tecnologias utilizadas


| Tecnologia | Versão ou utilização |
|---|---|
| Python | 3.12.3 |
| Sistema operacional | Linux (Ubuntu WSL) |
| Shell | Bash |
| Formato de entrada e saída | JSONL (UTF-8) |
| Armazenamento | Arquivo binário |
| Testes | pytest 7.4.4 |
| Ferramenta de execução | GNU Make |

### Bibliotecas utilizadas

- `struct`: conversão e manipulação de dados binários.
- `json`: leitura e escrita de dados no formato JSON.
- `os`: operações relacionadas ao sistema de arquivos.
- `pathlib`: manipulação de caminhos e diretórios.
- `pytest`: execução dos testes automatizados.
- `argparse`: interpretação dos argumentos de execução.

## 4. Pré-requisitos
Para executar o projeto, são necessários:
- Python 3 instalado.
- Git Bash ou outro ambiente com Bash.
- Sistema de arquivos com permissão de leitura e escrita.
- pytest 7.4.4 para executar os testes.
- GNU Make.

Pra instalar dependencias utilizar o comando:
  python3 -m pip install -r requirements.txt

## 5. Estrutura do projeto

A organização dos arquivos está dividida da seguinte maneira:

```text
Adaptive-Storage-Engine-Challenge/
│
├── src/
│   ├── engine/
│   │   ├── armazenamento_persistente.py
│   │   └── formatar.py
│   │
│   ├── entrada_saida.py
│   ├── gerar_workload.py
│   ├── leitura_argumento.py
│   ├── main.py
│   └── workload.jsonl
│
├── tests/
│   ├── teste_delete.py
│   ├── teste_get.py
│   ├── teste_put.py
│   └── teste_verify.py
│
├── dados/
│
├── run.sh
├── makefile
├── requirements.txt
└── README.md
```
## 6. Arquitetura do sistema

O projeto utiliza a organização **Heap File**, na qual os registros são armazenados sequencialmente em um arquivo binário.

Cada registro possui um cabeçalho de tamanho fixo de **13 bytes**, composto pelos seguintes campos:

| Campo | Tipo | Tamanho |
|:---|:---:|---:|
| Chave | `uint64` | 8 bytes |
| Operação | `uint8` | 1 byte |
| Tamanho do valor | `uint32` | 4 bytes |
| **Total** | | **13 bytes** |

A estrutura utiliza o formato `<QBI` da biblioteca `struct`, considerando a ordem *little-endian* e sem alinhamento adicional.

### Funcionamento das operações

**PUT – Inserção**

Grava um novo registro no final do arquivo binário, associando uma chave ao valor informado.

Caso a chave já exista, um novo registro é acrescentado. A versão mais recente passa a ser considerada válida.

**GET – Consulta**

Realiza uma busca sequencial pelos registros armazenados, identificando a operação mais recente associada à chave consultada.

Se o último registro válido for uma inserção, o sistema retorna o valor correspondente. Caso exista uma exclusão posterior, retorna `not_found`.

**DELETE – Exclusão**

Realiza a exclusão lógica de um registro, acrescentando um marcador de exclusão ao final do arquivo.

Os registros anteriores não são removidos fisicamente.

**VERIFY – Verificação**

Percorre o arquivo binário para verificar a integridade básica dos registros, identificando possíveis problemas, como:

- Cabeçalhos incompletos.
- Valores incompletos.
- Operações desconhecidas.
## 7. Como executar o projeto

Para executar o projeto utilizando GNU Make, utilize:

```bash
make run
```

O resultado da execução é registrado no arquivo:

```text
saida.jsonl
```

### Execução direta

Também é possível executar o projeto diretamente pelo script `run.sh`:

```bash
./run.sh --data-dir ./dados --input ./src/workload.jsonl --output ./saida.jsonl
```

O diretório informado em `--data-dir` é utilizado para armazenar os registros persistentes.
## 8. Argumentos de execução

O sistema recebe os seguintes argumentos:

| Argumento | Descrição |
|---|---|
| `--data-dir` | Diretório onde os dados persistentes serão armazenados. |
| `--input` | Caminho do arquivo JSONL de entrada. |
| `--output` | Caminho do arquivo JSONL de saída. |

## 9. Formato dos arquivos de entrada e saída

O sistema utiliza o formato **JSONL (JSON Lines)**, codificado em UTF-8.

Nesse formato, cada linha representa um objeto JSON independente.

### Exemplo de entrada (`workload.jsonl`)

```json
{"id":1,"op":"put","key":10,"value":"alfa"}
{"id":2,"op":"get","key":10}
{"id":3,"op":"delete","key":10}
{"id":4,"op":"verify"}
```

### Exemplo de saída (`saida.jsonl`)

```json
{"id":1,"status":"ok"}
{"id":2,"status":"ok","value":"alfa"}
{"id":3,"status":"ok"}
{"id":4,"status":"ok"}
```

### Resultados possíveis

- `ok`: operação executada com sucesso.
- `not_found`: chave não encontrada ou registro excluído.

Os registros persistentes são armazenados no arquivo binário:

```text
dados/dados.dat
```


## 10. Regras operacionais

PUT:  Insere um novo valor associado a uma chave. Se a chave já existir, a operação mais recente passa a ser considerada válida.

GET: Procura uma chave no arquivo persistente e retorna o valor correspondente à operação PUT mais recente, desde que não exista um DELETE posterior.

DELETE: Registra uma operação de exclusão para a chave informada. A exclusão é lógica, por meio de um marcador gravado no arquivo.

VERIFY: Percorre os registros persistentes para verificar a integridade básica do arquivo, identificando cabeçalhos ou valores incompletos e operações desconhecidas.

### Limitações conhecidas

- GET realiza uma busca sequencial pelos registros do arquivo.
- Atualizações e exclusões acrescentam novos registros ao arquivo.
- Registros antigos permanecem fisicamente armazenados.
- O projeto não possui compactação automática do arquivo.
- Não existe recuperação após falha abrupta do programa.
- busca sequencial e ausência de compactação automática.

## 12. Testes 

O projeto possui testes utilizando a biblioteca `pytest`.

Os arquivos de teste estão organizados no diretório `tests/`:

| Arquivo | Operação verificada |
|---|---|
| `teste_put.py` | Inserção de registros. |
| `teste_get.py` | Consulta de registros. |
| `teste_delete.py` | Exclusão lógica de registros. |
| `teste_verify.py` | Verificação da integridade dos registros. |

### Executar todos os testes

```bash
make test
```

### Executar um teste específico

Exemplo para testar a operação PUT:

```bash
make test-put
```

### Limpar arquivos temporários

Para remover os arquivos temporários gerados durante a execução:

```bash
make clean
```
