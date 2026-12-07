import pytest

from src.engine import armazenamento_persistente as motor
from src.engine.formatar import desserializador_do_cabecalho

def test_put_gravar_valor(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"

    motor.put(91, b"abc")

    conteudo = motor.ARQUIVO.read_bytes()

    assert len(conteudo) == 16
    assert conteudo[13:] == b"abc"

def test_put_valor_vazio(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    motor.put(91, b"")

    conteudo = motor.ARQUIVO.read_bytes()
    cabecalho = desserializador_do_cabecalho(conteudo[:13])

    assert len(conteudo) == 13
    assert cabecalho == (91, 1, 0)

def test_put_chave_negativa(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"

    with pytest.raises(ValueError, match="A chave está fora do intevalo!"):
        motor.put(-1, b"abc")

def test_pu_chave_limite(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    with pytest.raises(ValueError, match="A chave está fora do intevalo!"):
        motor.put(2**64, b"abc")

def test_put_chave_limite_maximo(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    motor.put(2**64 - 1, b"abc")

    conteudo = motor.ARQUIVO.read_bytes()
    cabecalho = desserializador_do_cabecalho(conteudo[:13])

    assert cabecalho == (2**64 - 1, 1, 3)

def test_put_chave_invalida(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
    
    with pytest.raises(TypeError, match="O valor da chave precisa ser um interio!"):
        motor.put("91", b"abc")

def test_put_valor_invalido(tmp_path):
    motor.ARQUIVO = tmp_path/ "dados.dat"
        
    with pytest.raises(TypeError, match="O valor deve ser em bytes."):
        motor.put(91, "abc")
