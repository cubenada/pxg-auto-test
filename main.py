# main.py
from src.utils.logger import info, success
from src.utils.timers import wait, measure_time, Timer

def main():
    info("Iniciando demonstração do logger e timer.")

    # Exemplo 1 — usando o context manager
    with measure_time("Bloco de espera 1"):
        wait(2)

    # Exemplo 2 — usando a classe Timer manual
    timer = Timer()
    timer.start()
    info("Executando processo manual temporizado...")
    wait(3)
    elapsed = timer.elapsed()
    success(f"Processo concluído em {elapsed:.2f}s")

    info("Finalizando demonstração.")

if __name__ == "__main__":
    main()
