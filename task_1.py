from tkinter import *
from tkinter import ttk
import requests

root = Tk()
root.title("Проверка соединений")
root.geometry("700x150")

tree = ttk.Treeview(root, columns=("url", "status", "code"), show="headings")
tree.heading("url", text="URL")
tree.column("url", width=300)
tree.heading("status", text="Статус")
tree.heading("code", text="Код")
tree.pack(fill="both", expand=True)

urls = [
    'https://github.com/',
    'https://www.binance.com/en',
    'https://tomtit.tomsk.ru/',
    'https://jsonplaceholder.typicode.com/',
    'https://moodle.tomtit-tomsk.ru/'
]

status_map = {
    200: "доступен",
    403: "вход запрещён",
    404: "не найден"
}

for url in urls:
    try:
        result = requests.get(url, timeout=5)
        code = result.status_code
        status = status_map.get(code, "ошибка сервера" if code >= 500 else "не доступен")
    except requests.exceptions.RequestException:
        status = "ошибка соединения"
        code = "-"

    tree.insert("", "end", values=(url, status, code))

root.mainloop()