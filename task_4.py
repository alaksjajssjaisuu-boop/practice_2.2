import requests

API_URL = "https://api.github.com"


def get_json(url: str):
    """GET-запрос к GitHub API с обработкой ошибок."""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 404:
            return None
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def show_profile() -> None:
    login = input("Введите имя пользователя GitHub: ").strip()
    if not login:
        print("Имя пользователя не может быть пустым.")
        return

    user = get_json(f"{API_URL}/users/{login}")
    if user is None:
        print("Пользователь не найден или ошибка соединения.")
        return

    print("\n=== Профиль пользователя ===")
    print(f"Имя: {user.get('name') or 'не указано'}")
    print(f"Ссылка на профиль: {user.get('html_url')}")
    print(f"Количество репозиториев: {user.get('public_repos')}")
    print("Количество обсуждений: недоступно без токена доступа")
    print(f"Количество подписок: {user.get('following')}")
    print(f"Количество подписчиков: {user.get('followers')}")


def show_repos() -> None:
    login = input("Введите имя пользователя GitHub: ").strip()
    if not login:
        print("Имя пользователя не может быть пустым.")
        return

    repos = get_json(f"{API_URL}/users/{login}/repos")
    if repos is None:
        print("Пользователь не найден или ошибка соединения.")
        return
    if not repos:
        print("У пользователя нет публичных репозиториев.")
        return

    print(f"\nРепозитории пользователя {login}:")
    for repo in repos:
        # количество просмотров API не отдаёт, показываем звёзды
        print(f"- {repo['name']} | {repo['html_url']} | "
              f"звёзды: {repo['stargazers_count']} | "
              f"язык: {repo.get('language') or 'не указан'} | "
              f"видимость: {repo.get('visibility', 'public')} | "
              f"ветка по умолчанию: {repo.get('default_branch', 'main')}")


def search_repos() -> None:
    query = input("Введите название для поиска: ").strip()
    if not query:
        print("Поисковый запрос не может быть пустым.")
        return

    data = get_json(f"{API_URL}/search/repositories?q={query}&per_page=10")
    if data is None:
        print("Ошибка соединения с GitHub API.")
        return

    found = data.get("items", [])
    if not found:
        print("Ничего не найдено.")
        return

    print(f"\nНайдено репозиториев: {data.get('total_count')} "
          f"(показаны первые {len(found)}):")
    for repo in found:
        print(f"- {repo['full_name']} | {repo['html_url']}")


MENU = """
=== Работа с GitHub API ===
1 - Просмотр профиля пользователя
2 - Репозитории пользователя
3 - Поиск репозиториев по названию
0 - Выход
"""


def main() -> None:
    while True:
        print(MENU)
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            show_profile()
        elif choice == "2":
            show_repos()
        elif choice == "3":
            search_repos()
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Такого пункта нет, выберите число от 0 до 3.")


if __name__ == "__main__":
    main()
