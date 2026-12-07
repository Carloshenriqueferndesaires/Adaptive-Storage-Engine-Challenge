from src.engine import armazenamento_persistente as motor
from src.engine.formatar import PUT, serializador_do_cabecalho


# verificar arquivo vazio
def test_verify_arquivo_vazio(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"
    motor.ARQUIVO.touch()

    assert motor.verify() is True


# verificar bytes
def test_verify_bytes(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"

    motor.put(10, b"Carlos")
    motor.put(20, b"Elyda")

    assert motor.verify() is True


# verificar arquivo incompleto ou com erro
def test_verify_arquivo_incompleto(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"
    motor.ARQUIVO.write_bytes(b"abc")

    assert motor.verify() is False


# valor incompleto
def test_verify_valor_incompleto(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"
    cabecalho = serializador_do_cabecalho(10, PUT, 6)
    motor.ARQUIVO.write_bytes(cabecalho + b"abc")

    assert motor.verify() is False