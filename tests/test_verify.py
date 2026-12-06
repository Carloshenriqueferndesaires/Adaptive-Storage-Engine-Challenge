import struct
from pathlib import Path
from tempfile import TemporaryDirectory
from engine import armazenamento_persistente as motor

#verificar bytes
with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    Path(motor.ARQUIVO).touch()

    assert motor.verify() is True

#verificar arquivo vazio
with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    motor.put(10, "Carlos")
    motor.put(20, "Elyda")

    assert motor.verify() is True

#verificar arquivo incompleto ou com error
with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    Path(motor.ARQUIVO).write_bytes(b"abc")

    assert motor.verify() is False

#valor incompleto
with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    cabecalho = struct.pack("<QI", 10, 6)

    Path(motor.ARQUIVO).write_bytes(cabecalho + b"abc")

    assert motor.verify() is False