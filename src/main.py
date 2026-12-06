from .leitura_argumento import carregar_argumentos
from .engine import armazenamento_persistente as motor
from .entrada_saida import ler_operacoes, escreve_resposta


def main():
    argumentos = carregar_argumentos()
    motor.configurar_armazenamento(argumentos.data_dir)

    with open(argumentos.output, "w", encoding="utf-8") as saida:
        for operacao in ler_operacoes(argumentos.input):
            op_id = operacao["id"]
            op = operacao["op"]

            if op == "put":
                chave = operacao["key"]
                valor = operacao["value"].encode("utf-8")
                motor.put(chave, valor)
                resposta = {"id": op_id, "status": "ok"}

            elif op == "get":
                chave = operacao["key"]
                valor = motor.get(chave)

                if valor is None:
                    resposta = {"id": op_id, "status": "not_found"}
                else:
                    resposta = {
                        "id": op_id,
                        "status": "ok",
                        "value": valor.decode("utf-8")
                    }

            elif op == "delete":
                chave = operacao["key"]
                motor.delete(chave)
                resposta = {"id": op_id, "status": "ok"}

            elif op == "verify":
                if motor.verify():
                    resposta = {"id": op_id, "status": "ok"}
                else:
                    resposta = {"id": op_id, "status": "error"}

            else:
                resposta = {"id": op_id, "status": "error"}

            escreve_resposta(saida, resposta)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())