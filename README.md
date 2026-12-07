## 1. Sobre o projeto

O Adaptive Storage Engine Challenge é um projeto desenvolvido para implementar um motor de armazenamento persistente em Python.

O sistema recebe operações de armazenamento por meio de um arquivo de workload, executa operações de inserção (PUT), consulta (GET) e exclusão (DELETE) e registra os resultados em um arquivo de saída.

## 2. Integrantes

- Integrante 1: Carlos Henrique Fernandes Aires
- Integrante 2: Flavio
- Integrante 3: Elyda

## 3. Linguagem e tecnologias utilizadas

- **Linguagem:** Python 3.
- **Versão utilizada:** Python 3.14.7.
- **Sistema:** Linux (Ubuntu WSL).
- **Shell:** Bash (Git Bash no Windows).
- **Formato de entrada e saída:** JSONL (UTF-8).
- **Armazenamento persistente:** arquivo binário.

### Bibliotecas utilizadas

- struct
- json
- os
- pathlib
- pytest

## 4. Pré-requisitos
Para executar o projeto, são necessários:
- Python 3 instalado.
- Git Bash ou outro ambiente com Bash.
- Sistema de arquivos com permissão de leitura e escrita.
- pytest 7.4.4 para executar os testes.
- GNU Make.

## 5. Estrutura do projeto

Adaptive-Storage-Engine-Challenge/
-src
--engine
__init__.py
armazenamento_persistente.py
formatar.py

-- testes
teste_put.py
teste_get.py
teste_delete.py
teste_verify.py

leitura_argumento.py
gerar_workload.py
main.py
workload.jsonl

dados
run.sh
makefile
requirements.txt
README.md

## 6. Arquitetura do sistema

projeto utiliza a organização Heap File, Cada registro possui um cabeçalho fixo de 13 bytes

PUT: grava um novo registro no final do arquivo.

GET: percorre os registros sequencialmente e considera a operação mais recente para a chave.

DELETE: grava um registro de exclusão no final do arquivo.

VERIFY: percorre o arquivo verificando a integridade dos registros.


## 7. Como executar o projeto

Para executar o projeto usa: make run

Resultado e salvo em: saida.jsonl

execuçao direta: ./run.sh --data-dir ./dados --input ./src/workload.jsonl --output ./saida.jsonl

## 8. Argumentos de execução

--data-dir : Diretório onde os dados persistentes serão armazenados
--input : Caminho do arquivo JSONL de entrada
--output : Caminho do arquivo JSONL de saída

## 9. Formato dos arquivos
utilizar  JSON em  UTF-8.

Exemplo:
{"id":1,"op":"put","key":10,"value":"alfa"}
{"id":2,"op":"get","key":10}
{"id":3,"op":"delete","key":10}
{"id":4,"op":"verify"}

registros persistentes são armazenados em dados.dat

Arquivo de saída
exemplo:
{"id":1,"status":"ok"}
{"id":2,"status":"ok","value":"alfa"}
{"id":3,"status":"ok"}
{"id":4,"status":"ok"}

quando nao se encontra uma chave aparece not_found


## 10. Regras operacionais

PUT:  Insere um novo valor associado a uma chave. Se a chave já existir, a operação mais recente passa a ser considerada válida.

GET: Procura uma chave no arquivo persistente e retorna o valor correspondente à operação PUT mais recente, desde que não exista um DELETE posterior.

DELETE: Registra uma operação de exclusão para a chave informada. A exclusão é lógica, por meio de um marcador gravado no arquivo.

VERIFY: Percorre os registros persistentes para verificar a integridade básica do arquivo, identificando cabeçalhos ou valores incompletos e operações desconhecidas.
## 11. Testes

Os teste são:

teste_put.py
teste_get.py
teste_delete.py
teste_verify.py


para executar todos eles: make test

para executa somente um: make test-put

limpar arquivos temporarios: make clean