import tkinter as tk
from tkinter import ttk
import psutil
import time


root = tk.Tk()
root.title("Системный монитор")
root.geometry("480x220")

tree = ttk.Treeview(root, columns=("name", "value"), show="headings")
tree.heading("name", text="Показатель")
tree.heading("value", text="Значение")

tree.column("name", width=220)
tree.column("value", width=240)

tree.pack(padx=20, pady=20, fill="both", expand=True)

def refresh():
    try:
        cpu_pct = psutil.cpu_percent(interval=1)
        freq = psutil.cpu_freq()
        mem = psutil.virtual_memory()
        dsk = psutil.disk_usage('/')

        data = [
            ("CPU",          f"{cpu_pct:.1f} %"),
            ("Частота CPU",  f"{freq.current:.0f} МГц" if freq else "—"),
            ("RAM",          f"{mem.used >> 30} / {mem.total >> 30} ГБ ({mem.percent:.1f}%)"),
            ("Диск /",       f"{dsk.used >> 30} / {dsk.total >> 30} ГБ ({dsk.percent:.1f}%)"),
            ("Время",        time.strftime("%H:%M:%S")),
        ]

        for item in tree.get_children():
            tree.delete(item)

        for name, val in data:
            tree.insert("", "end", values=(name, val))

    except:
        tree.insert("", "end", values=("Состояние", "ошибка получения данных"))

    root.after(3000, refresh)


refresh()
root.mainloop()