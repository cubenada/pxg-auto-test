# src/utils/logger.py
import os
from datetime import datetime

# ---------- Configuração de diretórios ----------
LOG_DIR = os.path.join(os.path.dirname(__file__), "../../logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, f"log_{datetime.now().strftime('%Y-%m-%d')}.txt")

# ---------- Cores ANSI ----------
class Colors:
    RESET = "\033[0m"
    GRAY = "\033[90m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    CYAN = "\033[96m"

# ---------- Função principal ----------
def log(message: str, level: str = "INFO", save: bool = True) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    color = {
        "INFO": Colors.CYAN,
        "SUCCESS": Colors.GREEN,
        "WARNING": Colors.YELLOW,
        "ERROR": Colors.RED,
        "DEBUG": Colors.GRAY,
    }.get(level.upper(), Colors.RESET)

    line = f"[{now}] [{level.upper()}] {message}"
    print(f"{color}{line}{Colors.RESET}")

    if save:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

# ---------- Funções auxiliares ----------
def info(msg): log(msg, "INFO")
def success(msg): log(msg, "SUCCESS")
def warning(msg): log(msg, "WARNING")
def error(msg): log(msg, "ERROR")
def debug(msg): log(msg, "DEBUG")
