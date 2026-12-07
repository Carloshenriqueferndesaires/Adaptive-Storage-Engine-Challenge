import json
from .engine.armazenamento_persistente import (
    put, get, delete, verify
)


def processar_workload(caminho_entrada, caminho_saida):

    with (
        open(caminho_entrada, "r", encoding="utf-8") as entrada,
        open(caminho_saida, "w", encoding="utf-8") as saida
    ):

        for linha in entrada:

            if not linha.strip():
                continue

            identificador = None

            try:
                operacao = json.loads(linha)

                identificador = operacao.get("id")
                tipo = operacao.get("op")
                chave = operacao.get("key")

                if tipo == "put":

                    put(chave, operacao["value"].encode("utf-8"))

                    resultado = {
                        "id": identificador,
                        "status": "ok"
                    }

                elif tipo == "get":

                    valor = get(chave)

                    if valor is None:
                        resultado = {
                            "id": identificador,
                            "status": "not_found"
                        }
                    else:
                        resultado = {
                            "id": identificador,
                            "status": "ok",
                            "value": valor.decode("utf-8")
                        }

                elif tipo == "delete":

                    delete(chave)

                    resultado = {
                        "id": identificador,
                        "status": "ok"
                    }

                elif tipo == "verify":

                    if verify():
                        resultado = {
                            "id": identificador,
                            "status": "ok"
                        }
                    else:
                        resultado = {
                            "id": identificador,
                            "status": "error",
                            "message": "falha na verificação."
                        }

                else:
                    raise ValueError(
                        f"Operação desconhecida: {tipo}"
                    )

            except Exception as erro:

                resultado = {
                    "id": identificador,
                    "status": "error",
                    "message": str(erro)
                }

            saida.write(
                json.dumps(resultado, ensure_ascii=False) + "\n"
            )
