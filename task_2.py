import time
import psutil

INTERVAL = 3  # период обновления в секундах


def show() -> None:
    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    mem_total = memory.total / (1024 ** 3)
    mem_used = memory.used / (1024 ** 3)
    mem_percent = memory.percent

    disk = psutil.disk_usage("/")
    disk_total = disk.total / (1024 ** 3)
    disk_used = disk.used / (1024 ** 3)
    disk_percent = disk.percent

    print("\n" + "=" * 50)
    print(f"Загрузка CPU: {cpu:.1f} %")
    print(f"Оперативная память: {mem_used:.1f} ГБ из {mem_total:.1f} ГБ "
          f"({mem_percent:.1f} % занято)")
    print(f"Диск: {disk_used:.1f} ГБ из {disk_total:.1f} ГБ "
          f"({disk_percent:.1f} % занято)")
    print("=" * 50)
    print("Остановить мониторинг: Ctrl+C")


print("=== Системный монитор ===")
print("Обновление каждые 3 секунды. Для выхода нажмите Ctrl+C.")

try:
    while True:
        show()
        time.sleep(INTERVAL)
except KeyboardInterrupt:
    print("\nМониторинг остановлен. До свидания!")
