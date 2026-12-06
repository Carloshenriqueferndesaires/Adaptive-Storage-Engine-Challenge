import struct
import os

from pathlib import Path
from src.leitura_argumento import carregar_argumentos
from .formatar import serializador_do_cabecalho, desserializador_do_cabecalho, PUT, DELETE

ARQUIVO = "dados.dat"
TAMANHO_DO_CABECALHO = 13

def configurar_armazenamento(caminho):
    global ARQUIVO

    os.makedirs(caminho, exist_ok=True)

    ARQUIVO = os.path.join(caminho, "dados.dat")


def put(chave: int, valor: bytes)-> None :

    if not isinstance(valor, bytes):
        raise TypeError("O valor deve ser em bytes.")

    if not isinstance(chave, int) or isinstance(chave, bool):
        raise TypeError("O valor da chave precisa ser um interio!")

    if not 0 <= chave <= (2**64 - 1):
        raise ValueError("A chave está fora do intevalo!")    

    tamanho = len(valor)

    if tamanho > (2**32 -1):
        raise ValueError("O tamanho está maior que o permitido!")
    
    cabecalho = serializador_do_cabecalho(
        chave,
        PUT,
        tamanho
    )

    with open(ARQUIVO, "ab") as arquivo:        
        arquivo.write(cabecalho)
        arquivo.write(valor)


def get(chave: int) -> bytes | None:

    valor_encontrado = None

    if not isinstance(chave, int) or isinstance(chave, bool):
        raise TypeError("O valor da chave precisa ser um interio!")

    if not 0 <= chave <= (2**64 - 1):
        raise ValueError("A chave está fora do intevalo!")   

    if not Path(ARQUIVO).exists():
        return None
    
    with open(ARQUIVO, "rb") as arquivo:

        while True:

            cabecalho = arquivo.read(TAMANHO_DO_CABECALHO)

            if not cabecalho:
                break

            if len(cabecalho) != TAMANHO_DO_CABECALHO:
                raise ValueError("Cabeçalho está incompleto!")
    
            chave_lida, operacao, tamanho = desserializador_do_cabecalho(
                cabecalho
            )

            if operacao not in (PUT, DELETE):
                raise ValueError("Essa operação não é conhecida!")

            valor_bytes = arquivo.read(tamanho)

            if len(valor_bytes) != tamanho:
                raise ValueError("Valor está incompleto!")

            if chave_lida == chave:
                if operacao == PUT:
                    valor_encontrado = valor_bytes

                elif operacao == DELETE:
                    valor_encontrado = None
    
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