from validator import is_valid_file_path as is_valid_path
from data_parser import parse

def get_employee_salary(data: str) -> float | None:
    """
    Отримує заробітну плату з рядка даних.
    Повертає число (float), якщо формат правильний, або None у разі помилки.
    Формат рядка: "Ім'я,Зарплата"
    """
    try:
        employee_data = parse(data, 2)
    except ValueError as e:
        print(f"Невірний формат даних: {data}. Очікується формат: 'Ім'я,Зарплата'.")
        return None

    try:
        salary = float(employee_data[1])
    except ValueError:
        print(f"Некоректне значення зарплати: {employee_data[1]} у рядку: {data}. Зарплата має бути числом.")
        return None

    return salary


def total_salary(path: str) -> tuple[float, float] | tuple[None, None]:
    """
    Обчислює загальну та середню заробітну плату розробників.
    Приймає шлях до текстового файлу з даними про зарплати.
    Повертає кортеж (загальна_сума, середня_зарплата) або (None, None), якщо файл не знайдено.
    """
    
    # Перевірка існування файлу
    if not is_valid_path(path):
        return (None, None)
    
    total = 0
    employees_count = 0

    # Читання файлу построчно
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            salary = get_employee_salary(line)
            if salary is not None:
                total += salary
                employees_count += 1

    # Якщо немає жодного працівника
    if employees_count == 0:
        return (0, 0)

    # Повертаємо загальну та середню зарплату
    return (total, total / employees_count)
