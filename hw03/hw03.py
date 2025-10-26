import sys
from pathlib import Path
from logger import log_directory, log_file, log_error

# Додаємо батьківську директорію у шлях пошуку модулів,
# щоб мати змогу імпортувати validator.py, який знаходиться рівнем вище.
sys.path.append(str(Path(__file__).resolve().parent.parent))

from validator import is_valid_directory_path as is_valid_path


def show_directory_structure(path: str):
    """
    Виводить структуру директорії у вигляді дерева.
    Приймає шлях до директорії.
    """

    # Перевіряємо, чи існує директорія за переданим шляхом.
    if not is_valid_path(path):
        log_error(f"Директорія за шляхом '{path}' не існує.")
        return

    # Якщо існує — рекурсивно обходимо її.
    iterate_directory(Path(path))


def iterate_directory(path: Path, offset: str = ""):
    """
    Рекурсивно обходить усі піддиректорії та файли,
    виводячи їх з відступами для зручності перегляду.
    """
    log_directory(f"{offset}{path.name}")  # Виводимо назву поточної директорії
    offset += "     "  # Збільшуємо відступ для вкладених елементів

    for el in path.iterdir():
        if el.is_dir():
            # Якщо елемент — директорія, заходимо в неї рекурсивно
            iterate_directory(el, offset)
        else:
            # Якщо елемент — файл, просто виводимо його ім’я
            log_file(f"{offset}{el.name}")


def main():
    """
    Основна функція: перевіряє аргументи командного рядка
    та запускає обхід директорії.
    """
    if len(sys.argv) != 2:
        log_error("Використання: python hw03.py <шлях/до/директорії>")
        return

    show_directory_structure(sys.argv[1])


if __name__ == "__main__":
    # Точка входу: код виконується лише при безпосередньому запуску hw03.py
    main()
