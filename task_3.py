import json
import os

import requests

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
SAVE_FILE = "save.json"


def load_rates() -> dict:
    """Получаем актуальные курсы с сайта ЦБ."""
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        return response.json()["Valute"]
    except requests.exceptions.RequestException:
        print("Ошибка: не удалось получить курсы валют. "
              "Проверьте подключение к интернету.")
        return {}


def show_rate(valute: dict) -> None:
    print(f"  {valute['CharCode']} ({valute['Name']}): "
          f"{valute['Value']:.4f} руб. за {valute['Nominal']} ед.")


def show_all(rates: dict) -> None:
    if not rates:
        print("Нет данных о курсах.")
        return
    print("\nТекущие курсы всех валют:")
    for valute in rates.values():
        show_rate(valute)


def show_one(rates: dict) -> None:
    code = input("Введите код валюты (например USD): ").strip().upper()
    if code not in rates:
        print(f"Валюта с кодом {code} не найдена.")
        return
    print(f"\nКурс {code}:")
    show_rate(rates[code])


def load_groups() -> dict:
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Не удалось прочитать файл save.json, начинаем с пустого списка.")
    return {}


def save_groups(groups: dict) -> None:
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(groups, file, ensure_ascii=False, indent=2)
    except OSError:
        print("Ошибка: не удалось сохранить группы в файл.")


def create_group(rates: dict) -> None:
    name = input("Введите название группы: ").strip()
    if not name:
        print("Название не может быть пустым.")
        return
    groups = load_groups()
    if name in groups:
        print("Группа с таким названием уже существует.")
        return
    groups[name] = []
    save_groups(groups)
    print(f"Группа '{name}' создана.")


def show_groups(rates: dict) -> None:
    groups = load_groups()
    if not groups:
        print("Созданных групп пока нет.")
        return
    print("\nВаши группы валют:")
    for name, codes in groups.items():
        print(f"\nГруппа '{name}':")
        if not codes:
            print("  (пусто)")
            continue
        for code in codes:
            if code in rates:
                show_rate(rates[code])
            else:
                print(f"  {code}: курс недоступен")


def add_to_group(rates: dict) -> None:
    groups = load_groups()
    if not groups:
        print("Сначала создайте группу (пункт меню 3).")
        return
    name = input("Введите название группы: ").strip()
    if name not in groups:
        print("Такой группы нет.")
        return
    code = input("Введите код валюты (например USD): ").strip().upper()
    if code not in rates:
        print("Такой валюты нет в списке ЦБ.")
        return
    if code in groups[name]:
        print("Эта валюта уже есть в группе.")
        return
    groups[name].append(code)
    save_groups(groups)
    print(f"Валюта {code} добавлена в группу '{name}'.")


def remove_from_group() -> None:
    groups = load_groups()
    if not groups:
        print("Созданных групп пока нет.")
        return
    name = input("Введите название группы: ").strip()
    if name not in groups:
        print("Такой группы нет.")
        return
    code = input("Введите код валюты для удаления: ").strip().upper()
    if code not in groups[name]:
        print("Этой валюты нет в группе.")
        return
    groups[name].remove(code)
    save_groups(groups)
    print(f"Валюта {code} удалена из группы '{name}'.")


MENU = """
=== Монитор курса валют (ЦБ РФ) ===
1 - Курсы всех валют
2 - Курс валюты по коду
3 - Создать группу валют
4 - Посмотреть все группы
5 - Добавить валюту в группу
6 - Удалить валюту из группы
0 - Выход
"""


def main() -> None:
    rates = load_rates()
    while True:
        print(MENU)
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            show_all(rates)
        elif choice == "2":
            show_one(rates)
        elif choice == "3":
            create_group(rates)
        elif choice == "4":
            show_groups(rates)
        elif choice == "5":
            add_to_group(rates)
        elif choice == "6":
            remove_from_group()
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Такого пункта нет, выберите число от 0 до 6.")


if __name__ == "__main__":
    main()
