from pathlib import Path
from tempfile import TemporaryDirectory
from src import armazenamento_persistente as motor

with TemporaryDirectory() as pasta:
    motor.ARQUIVO = str(Path(pasta) / "dados.dat")

    motor.put(10, "Carlos")
    motor.put(10, "Flavio")
    motor.put(20, "Elyda")
    assert motor.get(10) == "Flavio"
    assert motor.get(99) is None
    assert motor.get(20) == "Elyda"
