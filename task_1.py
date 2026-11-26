import requests

# Сайты из задания
URLS = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/",
]

HEADERS = {"User-Agent": "Mozilla/5.0"}  # без этого часть сайтов отвечает отказом


def status_text(code: int) -> str:
    """Переводим код ответа в понятный статус."""
    if 200 <= code < 300:
        return "доступен"
    if code in (401, 403):
        return "вход запрещен"
    if code == 404:
        return "не найден"
    if code >= 500:
        return "не доступен"
    return "не доступен"


def check(url: str) -> None:
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        print(f"{url} – {status_text(response.status_code)} – {response.status_code}")
    except requests.exceptions.Timeout:
        print(f"{url} – не доступен – нет ответа (таймаут)")
    except requests.exceptions.ConnectionError:
        print(f"{url} – не доступен – нет соединения с сайтом")
    except requests.exceptions.RequestException as error:
        print(f"{url} – не доступен – ошибка запроса ({error})")


print("=== Проверка доступности сайтов ===\n")
for url in URLS:
    check(url)
