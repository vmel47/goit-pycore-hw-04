from pathlib import Path

def is_valid_file_path(path: str) -> bool:
    """
    Перевіряє, чи існує файл за вказаним шляхом.
    Повертає True, якщо файл існує, інакше False.
    """
    norm_path = Path(path)
    return norm_path.exists() and norm_path.is_file()

def is_valid_directory_path(path: str) -> bool:
    """
    Перевіряє, чи існує директорія за вказаним шляхом.
    Повертає True, якщо директорія існує, інакше False.
    """
    norm_path = Path(path)
    return norm_path.exists() and norm_path.is_dir()