import json


def ler_operacoes(arquivo):
    with open(arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            if linha.strip():
                yield json.loads(linha)


def escreve_resposta(f, dados):
    f.write(json.dumps(dados, ensure_ascii=False) + "\n")