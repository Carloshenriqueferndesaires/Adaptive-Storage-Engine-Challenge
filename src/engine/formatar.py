import struct

# Q(unint64 = 8 bytes) + B(uint8 = 1 byte) + I(uint32 = 4 byytes) = 13 bytes
SIZE = struct.calcsize("<QBI")

PUT = 1
DELETE = 2


def serializador_do_cabecalho(
    chave: int,
    operacao: int,
    tamanho: int
)-> bytes:
    """Transforma os valores em bytes para armazenamento."""
    return struct.pack(
        "<QBI",
        chave,
        operacao,
        tamanho
    )

def desserializador_do_cabecalho(
    cabecalho: bytes
) -> tuple[int, int, int]:
    """Lê o cabeçalho e identifica as informações que ele representa."""
    if len(cabecalho) != SIZE:
        raise ValueError("Cabeçalho incompleto!")
    return struct.unpack("<QBI", cabecalho)

# cabecalho = serializador_do_cabecalho(91, PUT, 3)


# valor = b"Olá".encode("utf-8")

# print(len(valor))  # 4