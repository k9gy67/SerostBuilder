import os
import tkinter as tk
from tkinter import ttk, messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data.py")


def get_desktop_path():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    if not os.path.isdir(desktop):
        onedrive = os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop")
        if os.path.isdir(onedrive):
            return onedrive
        os.makedirs(desktop, exist_ok=True)
    return desktop


def escape_for_string(text):
    # Экранируем символы, которые могут сломать строку в коде
    return text.replace("\\", "\\\\").replace('"', '\\"')


def create_file():
    char_1 = entry_1.get().strip()
    char_2 = entry_2.get().strip()
    char_3 = entry_3.get().strip()

    if not (char_1 and char_2 and char_3):
        messagebox.showwarning("Ошибка", "Заполните все три характеристики.")
        return

    if not os.path.exists(DATA_PATH):
        messagebox.showerror("Ошибка", f"Не найден файл шаблона:\n{DATA_PATH}")
        return

    file_name = file_name_entry.get().strip() or "my_script"
    if not file_name.endswith(".py"):
        file_name += ".py"

    file_path = os.path.join(get_desktop_path(), file_name)
    if os.path.exists(file_path):
        if not messagebox.askyesno("Файл существует", f"Перезаписать {file_name}?"):
            return

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    content = (
        content
        .replace("{char_1}", escape_for_string(char_1))
        .replace("{char_2}", escape_for_string(char_2))
        .replace("{char_3}", escape_for_string(char_3))
    )

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    messagebox.showinfo("Готово", f"Файл создан:\n{file_path}")


root = tk.Tk()
root.title("SerostBuilder")
root.resizable(False, False)

frame = ttk.Frame(root, padding=20)
frame.grid(row=0, column=0)

ttk.Label(frame, text="Пароль:").grid(row=0, column=0, sticky="w", pady=5)
entry_1 = ttk.Entry(frame, width=30)
entry_1.grid(row=0, column=1, pady=5, padx=(10, 0))

ttk.Label(frame, text="Куда писать:").grid(row=1, column=0, sticky="w", pady=5)
entry_2 = ttk.Entry(frame, width=30)
entry_2.grid(row=1, column=1, pady=5, padx=(10, 0))

ttk.Label(frame, text="В какую соцсеть:").grid(row=2, column=0, sticky="w", pady=5)
entry_3 = ttk.Entry(frame, width=30)
entry_3.grid(row=2, column=1, pady=5, padx=(10, 0))

ttk.Label(frame, text="Имя файла:").grid(row=3, column=0, sticky="w", pady=5)
file_name_entry = ttk.Entry(frame, width=30)
file_name_entry.insert(0, "my_script")
file_name_entry.grid(row=3, column=1, pady=5, padx=(10, 0))

ttk.Button(frame, text="Создать файл на рабочем столе", command=create_file).grid(
    row=4, column=0, columnspan=2, pady=(15, 0)
)

root.mainloop()
