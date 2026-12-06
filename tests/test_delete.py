from pathlib import Path
from tempfile import TemporaryDirectory
from engine import armazenamento_persistente as motor

with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    motor.put(10, "Carlos")
    motor.put(20, "Elyda")
    motor.delete(10)
    assert motor.get(10) is None
    assert motor.get(20) == "Elyda"
    motor.put(10, "Flavio")
    assert motor.get(10) == "Flavio"