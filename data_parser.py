def parse(item: str, items_count_expected: int) -> list[str]:
    # Перевірка, чи рядок не є порожнім
    if not item or not item.strip():
        raise ValueError("Порожній рядок")

    # Розділення рядка та видалення зайвих пробілів у кожному елементі
    item_data = [p.strip() for p in item.rstrip("\n").split(",")]

    # Перевірка кількості елементів у рядку
    if len(item_data) != items_count_expected:
        raise ValueError("Невірний формат даних")

    # Перевірка, чи немає порожніх полів
    if any(p == "" for p in item_data):
        raise ValueError("Порожнє поле")

    return item_data
