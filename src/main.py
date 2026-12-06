from .leitura_argumento import carregar_argumentos
from .engine import armazenamento_persistente as motor
from .entrada_saida import ler_operacoes

def main():
    argumentos = carregar_argumentos()
    motor.configurar_armazenamento(argumentos.data_dir)

    for operacao in ler_operacoes(argumentos.input):
        print(operacao)

    return 0

if __name__ == "__main__":
    raise SystemExit(main())