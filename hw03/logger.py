from colorama import init, Fore

# Ініціалізуємо colorama для автоматичного скидання кольорів після кожного рядка
init(autoreset=True)

def log_directory(name: str):
    """Виводить назву директорії синім кольором."""
    print(Fore.BLUE + f"{name}/")

def log_file(name: str):
    """Виводить назву файлу жовтим кольором."""
    print(Fore.YELLOW + f"{name}")

def log_error(message: str):
    """Виводить повідомлення про помилку червоним кольором."""
    print(Fore.RED + f"{message}")
