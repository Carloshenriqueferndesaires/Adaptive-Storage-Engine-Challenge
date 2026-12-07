import json
from string import ascii_letters, digits
from random import choice, choices, randint

operacoes = ["put", "get", "delete"]

quantidade = int(input("Quantidade de operações: "))

with open("workload.jsonl", "w", encoding="utf-8") as arquivo:

    for id_operacao in range(1, quantidade + 1):

        tipo = choice(operacoes)
        chave = randint(1, max(10, quantidade // 2))

        if tipo == "put":
            tamanho = randint(1, 100)
            valor = "".join(choices(ascii_letters + digits, k=tamanho))
            
            operacao = {
                "id": id_operacao,
                "op": "put",
                "key": chave,
                "value": valor
            }

        elif tipo == "get":
            operacao = {
                "id": id_operacao,
                "op": "get",
                "key": chave
            }

        else :
            operacao = {
                "id": id_operacao,
                "op": "delete",
                "key": chave
            }
            
        
        arquivo.write(json.dumps(operacao) + "\n")

print(f"{quantidade} operações geradas.")
