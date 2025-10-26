from validator import is_valid_file_path as is_valid_path
from data_parser import parse

def get_cat_data(data: str) -> dict | None:
    """
    Отримує інформацію про кота з рядка даних.
    Повертає словник з інформацією, якщо формат правильний, або None у разі помилки.
    Формат рядка: Айді,Ім'я,Вік
    """
    try:
        # Розбираємо рядок за допомогою функції parse
        cat_data = parse(data, 3)
    except ValueError as e:
        print(f"Невірний формат даних: {data}. Очікується формат: 'Айді,Ім'я,Вік'.")
        return None

    age = cat_data[2]

    # Перевіряємо, чи вік є числом
    if not is_age_valid(age):
        print(f"Некоректне значення віку: {age} у рядку: {data}. Вік має бути числом.")
        return None
    
    cat_id = cat_data[0]
    name = cat_data[1]

    # Формуємо словник з даними про кота
    return {
        "id": cat_id,
        "name": name,
        "age": age,
    }

def is_age_valid(age_str: str) -> bool:
    """
    Перевіряє, чи вік можна перетворити у число
    """
    try:
        age = float(age_str)
    except ValueError:
        return False
    return age >= 0

def get_cats_info(path) -> list[dict]:
    """
    Зчитує файл з інформацією про котів та повертає список словників
    """
    # Перевірка існування файлу
    if not is_valid_path(path):
        return []
    
    print(path)
    
    cats = []
    # Відкриваємо файл для читання
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            # Отримуємо інформацію про кота з кожного рядка
            cat_info = get_cat_data(line)
            if cat_info is not None:
                cats.append(cat_info)
    
    return cats
