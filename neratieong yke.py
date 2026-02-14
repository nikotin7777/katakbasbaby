import tkinter as tk
from tkinter import ttk, messagebox
import random

def generate_key():
    chars = 'qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM123456789/*-+!@#$%^&*()_'
    length = int(length_entry.get()) if length_entry.get().isdigit() else 20  # длина по умолчанию 20
    
    key = ''.join(random.choice(chars) for _ in range(length))
    key_var.set(key)
    
    # Автоматическое копирование в буфер обмена (опционально)
    root.clipboard_clear()
    root.clipboard_append(key)
    messagebox.showinfo("Готово!", f"Ключ скопирован в буфер:\n{key}")

# Настройка основного окна
root = tk.Tk()
root.title("Генератор случайных ключей")
root.geometry("400x200")

# Переменные
key_var = tk.StringVar()

# Виджеты
frame = ttk.Frame(root, padding="10")
frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(frame, text="Длина ключа:").grid(row=0, column=0, sticky=tk.W)
length_entry = ttk.Entry(frame)
length_entry.insert(0, "20")  # значение по умолчанию
length_entry.grid(row=0, column=1, sticky=tk.EW)

generate_btn = ttk.Button(frame, text="Сгенерировать", command=generate_key)
generate_btn.grid(row=1, column=0, columnspan=2, pady=10)

ttk.Label(frame, text="Сгенерированный ключ:").grid(row=2, column=0, sticky=tk.W)
key_label = ttk.Entry(frame, textvariable=key_var, state="readonly", width=40)
key_label.grid(row=2, column=1, sticky=tk.EW)

# Настройка отступов и растягивания
for child in frame.winfo_children():
    child.grid_configure(padx=5, pady=5)

root.mainloop()