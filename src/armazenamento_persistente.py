from src.leitura_argumento import carregar_argumentos
import struct
import os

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

if __name__ == "__main__":
    argumentos = carregar_argumentos()
    configurar_armazenamento(argumentos.data_dir)