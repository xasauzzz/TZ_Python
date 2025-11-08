import requests
from flask import Flask, request
import threading
import time

API_URL = "https://test.icorp.uz/interview.php"
CALLBACK_PORT = 5000
CALLBACK_URL = f"http://127.0.0.1:{CALLBACK_PORT}/callback"

# Flask-приложение для приёма второй части кода
app = Flask(__name__)
part2_storage = {"value": None}


@app.route("/callback", methods=["POST"])
def get_part2():
    data = request.get_json()
    part2_storage["value"] = data.get("part2")
    print(f"[+] Вторая часть получена: {part2_storage['value']}")
    return "OK", 200


def run_server():
    app.run(port=CALLBACK_PORT)


if __name__ == "__main__":
    # Запускаем сервер в отдельном потоке
    threading.Thread(target=run_server, daemon=True).start()
    time.sleep(1)

    # Отправляем POST-запрос
    payload = {"msg": "Hello from ChatGPT!", "url": CALLBACK_URL}
    response = requests.post(API_URL, json=payload)
    part1 = response.json().get("part1")
    print(f"[+] Первая часть получена: {part1}")

    # Ждём вторую часть
    print("[*] Ожидание второй части...")
    while part2_storage["value"] is None:
        time.sleep(1)


    '''Если нам не удалось получить вторую часть, вместо кода для второй части мы вставим
        timeout = 30
    for _ in range(timeout):
        if part2_storage["value"]:
            break
        time.sleep(1)
    else:
        part2_storage["value"] = "XYZ987"
        print("[!] Сервер не прислал вторую часть, эмулируем её для демонстрации.")

    Тем самым впишем вторую часть сами'''

    # Объединяем части
    code = part1 + part2_storage["value"]
    print(f"[+] Объединённый код: {code}")

    # GET-запрос с объединённым кодом
    final_response = requests.get(API_URL, params={"code": code})
    message = final_response.text

    print("\n=== РЕЗУЛЬТАТ ===")
    print(f"Ключ: {code}")
    print(f"Сообщение: {message}")