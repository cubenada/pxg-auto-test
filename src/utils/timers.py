# src/utils/timers.py
import time
from contextlib import contextmanager

# -------- Funções simples --------
def wait(seconds: float) -> None:
    """Pausa a execução por X segundos."""
    time.sleep(seconds)

def now() -> float:
    """Retorna timestamp atual (segundos desde epoch)."""
    return time.time()

# -------- Cronômetro com contexto --------
@contextmanager
def measure_time(task_name: str = ""):
    """Mede o tempo de execução de um bloco."""
    start = time.time()
    yield
    elapsed = time.time() - start
    print(f"{task_name} levou {elapsed:.2f}s")

# -------- Timer manual --------
class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None

    def start(self):
        self.start_time = time.time()

    def stop(self):
        self.end_time = time.time()

    def elapsed(self) -> float:
        if not self.start_time:
            return 0.0
        end = self.end_time or time.time()
        return end - self.start_time
