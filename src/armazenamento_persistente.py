import struct
import os
import json
import sys

RAIZ_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if RAIZ_PROJETO not in sys.path:
    sys.path.insert(0, RAIZ_PROJETO)
    
from src.leitura_argumento import carregar_argumentos
ARQUIVO = "dados.dat"

def configurar_armazenamento(caminho):
    global ARQUIVO

    os.makedirs(caminho, exist_ok=True)

    ARQUIVO = os.path.join(caminho, "dados.dat")


def put(chave, valor):

    valor_bytes = valor.encode("utf-8")

    with open(ARQUIVO, "ab") as arquivo:

        cabecalho = struct.pack(
            "<QI",
            chave,
            len(valor_bytes)
        )

        arquivo.write(cabecalho)
        arquivo.write(valor_bytes)


def get(chave):

    with open(ARQUIVO, "rb") as arquivo:
        valor_encontrado = None

        while True:

            cabecalho = arquivo.read(12)

            if not cabecalho:
                break

            chave_lida, tamanho = struct.unpack(
                "<QI",
                cabecalho
            )

            valor_bytes = arquivo.read(tamanho)

            if chave_lida == chave:
                valor_encontrado = valor_bytes.decode("utf-8")
    
        return valor_encontrado


def delete(chave):

    registros = []

    with open(ARQUIVO, "rb") as arquivo:

        while True:

            cabecalho = arquivo.read(12)

            if not cabecalho:
                break

            chave_lida, tamanho = struct.unpack(
                "<QI",
                cabecalho
            )

            valor_bytes = arquivo.read(tamanho)

            if chave_lida != chave:
                registros.append(
                    (chave_lida, valor_bytes)
                )

    with open(ARQUIVO, "wb") as arquivo:

        for chave_lida, valor_bytes in registros:

            cabecalho = struct.pack(
                "<QI",
                chave_lida,
                len(valor_bytes)
            )

            arquivo.write(cabecalho)
            arquivo.write(valor_bytes)

def verify():
    with open(ARQUIVO, "rb") as arquivo:
        while True:
            cabecalho = arquivo.read(12)

            if len(cabecalho) == 0:
                break

            if len(cabecalho) < 12:
                return False

            chave_lida, tamanho = struct.unpack(
                "<QI",
                cabecalho
            )

            valor_bytes = arquivo.read(tamanho)

            if len(valor_bytes) != tamanho:
                return False

    return True

def processar_workload(caminho_entrada, caminho_saida):

    with open(caminho_entrada, "r", encoding="utf-8") as entrada, \
            open(caminho_saida, "w", encoding="utf-8") as saida:

        for linha in entrada:

            if not linha.strip():
                continue

            operacao = json.loads(linha)

            identificador = operacao.get("id")
            tipo = operacao.get("op")
            chave = operacao.get("key")

            if tipo == "put":

                put(chave, operacao["value"])

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok"
                }

            elif tipo == "get":

                valor = get(chave)

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok",
                    "value": valor
                }

            elif tipo == "delete":

                delete(chave)

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok"
                }

            else:
                raise ValueError(
                    f"Operação desconhecida: {tipo}"
                )

            saida.write(
                json.dumps(resultado, ensure_ascii=False) + "\n"
            )



if __name__ == "__main__":
    argumentos = carregar_argumentos()
    configurar_armazenamento(argumentos.data_dir)
    processar_workload(argumentos.input,argumentos.output)