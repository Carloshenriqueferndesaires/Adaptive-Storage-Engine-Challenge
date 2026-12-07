import json
from random import randint

quantidade = int(input("Quantidade de operações: "))

with open("workload.jsonl", "w", encoding="utf-8") as arquivo:

    id_operacao = 1

    for i in range(1, quantidade + 1):

        tipo = (i - 1) % 3

        chave = randint(1, max(100, quantidade // 2))

        if tipo == 0:
            operacao = {
                "id": id_operacao,
                "op": "put",
                "key": chave,
                "value": f"valor-{chave}"
            }

        elif tipo == 1:
            operacao = {
                "id": id_operacao,
                "op": "get",
                "key": chave
            }

        else:
            operacao = {
                "id": id_operacao,
                "op": "delete",
                "key": chave
            }

        arquivo.write(json.dumps(operacao) + "\n")

        id_operacao += 1

print(f"{quantidade} operações geradas.")