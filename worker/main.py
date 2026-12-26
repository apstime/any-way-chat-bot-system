# Воркер бота official test: ходит на тестовый сервер (worker/server_demo.py)
# и возвращает строку. Работает в песочнице движка: сеть можно, файлы — нет.

import urllib.request


def run(value):
    url = str(value)
    if not url:
        url = "http://127.0.0.1:8765/ping"
    with urllib.request.urlopen(url, timeout=5) as resp:
        data = resp.read().decode("utf-8", errors="replace")
    return "ok: " + data
