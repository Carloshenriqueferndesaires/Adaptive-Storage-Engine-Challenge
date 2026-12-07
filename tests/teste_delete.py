from src.engine import armazenamento_persistente as motor


def test_delete_e_reinsercao(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"

    motor.put(10, b"Carlos")
    motor.put(20, b"Elyda")
    motor.delete(10)

    assert motor.get(10) is None
    assert motor.get(20) == b"Elyda"

    motor.put(10, b"Flavio")
    assert motor.get(10) == b"Flavio"