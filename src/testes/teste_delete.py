from src.engine import armazenamento_persistente as motor


def test_delete_e_reinsercao(tmp_path):
    motor.ARQUIVO = tmp_path / "dados.dat"

    motor.put(1, b"Carlos")
    motor.put(2, b"Elyda")
    motor.delete(1)

    assert motor.get(1) is None
    assert motor.get(2) == b"Elyda"

    motor.put(1, b"Flavio")
    assert motor.get(1) == b"Flavio"