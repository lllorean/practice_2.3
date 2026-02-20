from tkinter import *
from tkinter import ttk, messagebox
import requests, json, os

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
FILE = "resource/save.json"

groups = {}
if os.path.exists(FILE):
    try:
        with open(FILE, encoding="utf-8") as f:
            groups = json.load(f)
    except:
        pass

rates = {}
try:
    r = requests.get(URL, timeout=5)
    rates = r.json()["Valute"] if r.ok else {}
except:
    pass

def save():
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(groups, f, ensure_ascii=False)
        messagebox.showinfo("Сохранено", "Группы сохранены")
    except:
        messagebox.showerror("Ошибка", "Не удалось сохранить")

def show_all():
    tree.delete(*tree.get_children())
    if not rates:
        tree.insert("", "end", values=("", "Курсы не загружены", ""))
        return
    for c, d in rates.items():
        tree.insert("", "end", values=(c, d["Name"], f"{d['Value']} ₽"))
    edit.pack_forget()
    back.pack(fill=X, pady=4)

def find():
    code = ent.get().strip().upper()
    if not code:
        return
    tree.delete(*tree.get_children())
    if code in rates:
        d = rates[code]
        tree.insert("", "end", values=(code, d["Name"], f"{d['Value']} ₽"))
    else:
        tree.insert("", "end", values=(code, "не найдена", ""))
    edit.pack_forget()
    back.pack(fill=X, pady=4)

def new_group():
    name = ent.get().strip()
    if name and name not in groups:
        groups[name] = []
        save()
        show_groups()
        ent.delete(0, END)

def show_groups():
    tree.delete(*tree.get_children())
    if not groups:
        tree.insert("", "end", values=("", "Групп пока нет", ""))
    else:
        for g, lst in groups.items():
            tree.insert("", "end", values=(g, "группа", ", ".join(lst) or "пусто"))
    edit.pack(fill=X, side=BOTTOM, pady=6)
    back.pack_forget()

def toggle():
    sel = tree.selection()
    if not sel:
        return
    group = tree.item(sel)["values"][0]
    if group not in groups:
        return
    code = ent.get().strip().upper()
    if not code or code not in rates:
        return
    if code in groups[group]:
        groups[group].remove(code)
    else:
        groups[group].append(code)
    save()
    show_groups()
    ent.delete(0, END)

def del_group():
    sel = tree.selection()
    if not sel:
        return
    g = tree.item(sel)["values"][0]
    if g not in groups:
        return
    if messagebox.askyesno("Удалить?", f"Удалить группу «{g}» ?"):
        del groups[g]
        save()
        show_groups()

root = Tk()
root.title("Курсы валют + группы")
root.geometry("960x520")

ent = Entry(root)
ent.pack(fill=X, padx=8, pady=6)

f = Frame(root)
f.pack(fill=X, padx=8)
for txt, cmd in [
    ("Все курсы", show_all),
    ("Найти", find),
    ("Новая группа", new_group),
    ("Группы", show_groups),
    ("Сохранить", save)
]:
    Button(f, text=txt, command=cmd, width=12).pack(side=LEFT, padx=4)

tree = ttk.Treeview(root, columns=("1","2","3"), show="headings")
tree.heading("1", text="Код / Группа")
tree.heading("2", text="Название")
tree.heading("3", text="Курс / Состав")
tree.column("1", width=100)
tree.column("2", width=260)
tree.column("3", width=480)
tree.pack(fill=BOTH, expand=True, padx=8, pady=4)

back = Button(root, text="Назад", command=show_groups)
edit = Frame(root)
Label(edit, text="Код валюты").pack(side=LEFT, padx=5)
Button(edit, text="Добавить / Удалить", command=toggle).pack(side=LEFT, padx=4)
Button(edit, text="Удалить группу", command=del_group).pack(side=LEFT, padx=4)

show_groups()
root.mainloop()