import json
from .engine.armazenamento_persistente import put, get, delete

def processar_workload(caminho_entrada, caminho_saida):

   with (
    open(caminho_entrada, "r", encoding="utf-8") as entrada,
    open(caminho_saida, "w", encoding="utf-8") as saida
):

        for linha in entrada:

            if not linha.strip():
                continue

            operacao = json.loads(linha)

            identificador = operacao.get("id")
            tipo = operacao.get("op")
            chave = operacao.get("key")

            if tipo == "put":

                put(chave, operacao["value"].encode("utf-8"))

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok"
                }

            elif tipo == "get":

                valor = get(chave)

                if valor is not None:
                 valor = valor.decode("utf-8")

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok",
                    "value": valor
                }

            elif tipo == "delete":

                delete(chave)

                resultado = {
                    "id": identificador,
                    "op": tipo,
                    "status": "ok"
                }

            else:
                raise ValueError(
                    f"Operação desconhecida: {tipo}"
                )

            saida.write(
                json.dumps(resultado, ensure_ascii=False) + "\n"
            )