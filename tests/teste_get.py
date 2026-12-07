from pathlib import Path
from src.engine import armazenamento_persistente as motor

def test_get_valor(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"

    motor.put(91, b"Elyda")

    resultado = motor.get(91)

    assert resultado == b"Elyda"

def test_get_valor_vazio(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"

    motor.put(91, b"")

    resultado = motor.get(91)

    assert resultado == b""
    assert resultado is not None

def test_get_chave_nao_existe(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"

    resultado = motor.get(91)

    assert resultado is None

def test_get_ultimo_valor_atualizado(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    motor.put(91, b"Flavio")
    motor.put(91, b"Elyda")

    resultado = motor.get(91)

    assert resultado == b"Elyda"

def test_get_depois_do_delete(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    motor.put(10, b"Carlos")
    motor.delete(10)

    resultado = motor.get(10)

    assert resultado is None

def test_get_depois_do_delete_depois_put(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    motor.put(10, b"Carlos")
    motor.delete(10)
    motor.put(10, b"Elyda")

    resultado = motor.get(10)

    assert resultado == b"Elyda"

def test_get_em_arquivo_vazio(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    Path(motor.ARQUIVO).touch()

    resultado = motor.get(91)
    
    assert resultado is None

    