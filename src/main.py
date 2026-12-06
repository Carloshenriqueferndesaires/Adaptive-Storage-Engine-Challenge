from .leitura_argumento import carregar_argumentos
from .engine import armazenamento_persistente as motor
from .entrada_saida import processar_workload

def main():
    argumentos = carregar_argumentos()
    motor.configurar_armazenamento(argumentos.data_dir)

    processar_workload(argumentos.input, argumentos.output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())