import tkinter as tk
from tkinter import ttk, messagebox
import requests

USER_URL = "https://api.github.com/users/"
REPOS_URL = "https://api.github.com/users/"
SEARCH_URL = "https://api.github.com/search/repositories"


class GitHubApp:
    def __init__(self, root):
        self.root = root
        root.title("GitHub — просто")
        root.geometry("420x340")

        tk.Label(root, text="Имя пользователя:").pack(pady=8)
        self.user_entry = ttk.Entry(root, width=35)
        self.user_entry.pack(pady=5, padx=20)

        tk.Button(root, text="Посмотреть профиль", command=self.view_profile).pack(pady=6, fill="x", padx=60)
        tk.Button(root, text="Показать репозитории", command=self.list_repos).pack(pady=6, fill="x", padx=60)

        tk.Label(root, text="Поиск репозиториев:").pack(pady=12)
        self.search_entry = ttk.Entry(root, width=35)
        self.search_entry.pack(pady=5, padx=20)

        tk.Button(root, text="Поиск", command=self.search_repos).pack(pady=6, fill="x", padx=60)

    def get_user_info(self, username):
        url = f"{USER_URL}{username}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить данные: {e}")
            return None

    def view_profile(self):
        username = self.user_entry.get().strip()
        if not username:
            messagebox.showwarning("Внимание", "Введите имя пользователя!")
            return

        data = self.get_user_info(username)
        if data:
            name = data.get('name') or data['login']
            text = f"Имя: {name}\n"
            text += f"Профиль: {data['html_url']}\n"
            text += f"Репозиториев: {data['public_repos']}\n"
            text += f"Подписчиков: {data['followers']}"
            messagebox.showinfo("Профиль", text)

    def get_user_repos(self, username):
        url = f"{REPOS_URL}{username}/repos"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить репозитории: {e}")
            return None

    def list_repos(self):
        username = self.user_entry.get().strip()
        if not username:
            messagebox.showwarning("Внимание", "Введите имя пользователя!")
            return

        repos = self.get_user_repos(username)
        if repos:
            win = tk.Toplevel(self.root)
            win.title(f"Репозитории — {username}")

            tree = ttk.Treeview(win, columns=("name", "lang"), show="headings")
            tree.heading("name", text="Название")
            tree.heading("lang", text="Язык")
            tree.column("name", width=280)
            tree.column("lang", width=120)

            for repo in repos:
                tree.insert("", "end", values=(
                    repo["name"],
                    repo["language"] or "—"
                ))

            tree.pack(fill="both", expand=True, padx=10, pady=10)

    def search_repos(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Внимание", "Введите запрос для поиска!")
            return

        params = {"q": query}
        try:
            response = requests.get(SEARCH_URL, params=params)
            response.raise_for_status()
            items = response.json().get("items", [])
        except Exception as e:
            messagebox.showerror("Ошибка", f"Поиск не удался: {e}")
            return

        if items:
            win = tk.Toplevel(self.root)
            win.title(f"Поиск: {query}")

            tree = ttk.Treeview(win, columns=("name", "owner", "lang"), show="headings")
            tree.heading("name", text="Название")
            tree.heading("owner", text="Автор")
            tree.heading("lang", text="Язык")
            tree.column("name", width=240)
            tree.column("owner", width=140)
            tree.column("lang", width=100)

            for item in items[:15]:
                tree.insert("", "end", values=(
                    item["name"],
                    item["owner"]["login"],
                    item["language"] or "—"
                ))

            tree.pack(fill="both", expand=True, padx=10, pady=10)
        else:
            messagebox.showinfo("Результат", "Ничего не найдено")


if __name__ == "__main__":
    root = tk.Tk()
    app = GitHubApp(root)
    root.mainloop()