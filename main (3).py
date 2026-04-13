import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import random
import csv
import os
import re

class WBAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("WB-STAT ANALYZER")
        self.root.geometry("550x680")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)
        
        self.center_window()
        self.last_result = None
        self.demo_mode = tk.BooleanVar(value=False)
        self.create_widgets()
    
    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (550 // 2)
        y = (self.root.winfo_screenheight() // 2) - (680 // 2)
        self.root.geometry(f"550x680+{x}+{y}")
    
    def toggle_mode(self):
        if self.demo_mode.get():
            self.api_frame.pack_forget()
        else:
            self.api_frame.pack(fill="x", pady=(10, 0), before=self.date_label)
    
    def paste_artikul(self):
        try:
            text = self.root.clipboard_get().strip()
            
            if not text.isdigit() or len(text) < 5 or len(text) > 10:
                messagebox.showerror("Ошибка", "Не удалось вставить. Сначала скопируйте артикул (Ctrl+C)")
                return
            
            self.entry_nm.delete(0, tk.END)
            self.entry_nm.insert(0, text)
            
        except:
            messagebox.showerror("Ошибка", "Не удалось вставить. Сначала скопируйте артикул (Ctrl+C)")
    
    def paste_api(self):
        try:
            text = self.root.clipboard_get().strip()
            
            if not text:
                messagebox.showerror("Ошибка", "Не удалось вставить. Сначала скопируйте API ключ (Ctrl+C)")
                return
            
            if len(text) > 160:
                messagebox.showerror("Ошибка", f"API ключ слишком длинный\nМаксимум 160 символов\n(сейчас {len(text)} символов)")
                return
            
            self.entry_api.delete(0, tk.END)
            self.entry_api.insert(0, text)
            
        except:
            messagebox.showerror("Ошибка", "Не удалось вставить. Сначала скопируйте API ключ (Ctrl+C)")
    
    def clear_api(self):
        self.entry_api.delete(0, tk.END)
    
    def validate_artikul_input(self, action, value_if_allowed):
        if action == '1':
            if len(value_if_allowed) <= 10 and re.match(r'^[0-9]*$', value_if_allowed):
                return True
            return False
        return True
    
    def validate_api_input(self, action, value_if_allowed):
        if action == '1':
            if len(value_if_allowed) <= 160:
                return True
            return False
        return True
    
    def create_widgets(self):
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=50)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        tk.Label(title_frame, text="WB-STAT ANALYZER", 
                font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(expand=True)
        
        main_frame = tk.Frame(self.root, bg="#f0f0f0", padx=20, pady=10)
        main_frame.pack(fill="both", expand=True)
        
        mode_frame = tk.Frame(main_frame, bg="#f0f0f0")
        mode_frame.pack(fill="x", pady=(0, 15))
        
        tk.Label(mode_frame, text="Режим работы:", font=("Arial", 10, "bold"), 
                bg="#f0f0f0").pack(side="left", padx=(0, 10))
        
        api_radio = tk.Radiobutton(mode_frame, text="Основной режим", variable=self.demo_mode, 
                                    value=False, command=self.toggle_mode, bg="#f0f0f0",
                                    font=("Arial", 9))
        api_radio.pack(side="left", padx=(0, 15))
        
        demo_radio = tk.Radiobutton(mode_frame, text="Демо-режим", variable=self.demo_mode, 
                                     value=True, command=self.toggle_mode, bg="#f0f0f0",
                                     font=("Arial", 9))
        demo_radio.pack(side="left")
        
        tk.Label(main_frame, text="Артикул:", font=("Arial", 10, "bold"), 
                bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(0, 3))
        
        entry_frame = tk.Frame(main_frame, bg="#f0f0f0")
        entry_frame.pack(fill="x")
        
        vcmd_artikul = (self.root.register(self.validate_artikul_input), '%d', '%P')
        
        self.entry_nm = tk.Entry(entry_frame, font=("Arial", 11), relief="solid", bd=1,
                                  validate="key", validatecommand=vcmd_artikul)
        self.entry_nm.pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 5))
        
        btn_paste_artikul = tk.Button(entry_frame, text="📋 Вставить", command=self.paste_artikul,
                                       bg="#FF9800", fg="white", font=("Arial", 9, "bold"),
                                       relief="flat", padx=10, cursor="hand2")
        btn_paste_artikul.pack(side="right")
        
        self.api_frame = tk.Frame(main_frame, bg="#f0f0f0")
        
        tk.Label(self.api_frame, text="API ключ Wildberries:", font=("Arial", 10, "bold"), 
                bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(0, 3))
        
        api_entry_frame = tk.Frame(self.api_frame, bg="#f0f0f0")
        api_entry_frame.pack(fill="x")
        
        vcmd_api = (self.root.register(self.validate_api_input), '%d', '%P')
        
        self.entry_api = tk.Entry(api_entry_frame, font=("Arial", 11), relief="solid", bd=1, show="*",
                                   validate="key", validatecommand=vcmd_api)
        self.entry_api.pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 5))
        
        btn_paste_api = tk.Button(api_entry_frame, text="📋 Вставить", command=self.paste_api,
                                   bg="#FF9800", fg="white", font=("Arial", 9, "bold"),
                                   relief="flat", padx=10, cursor="hand2")
        btn_paste_api.pack(side="left", padx=(0, 5))
        
        btn_clear_api = tk.Button(api_entry_frame, text="🗑️ Очистить", command=self.clear_api,
                                   bg="#f44336", fg="white", font=("Arial", 9, "bold"),
                                   relief="flat", padx=10, cursor="hand2")
        btn_clear_api.pack(side="right")
        
        tk.Label(self.api_frame, text="Получить ключ: https://seller.wildberries.ru/", 
                font=("Arial", 8), bg="#f0f0f0", fg="gray", anchor="w").pack(anchor="w", pady=(2, 0))
        
        self.date_label = tk.Label(main_frame, text="Дата начала:", font=("Arial", 10, "bold"), 
                                    bg="#f0f0f0", anchor="w")
        
        self.date_label.pack(anchor="w", pady=(10, 3))
        date_frame1 = tk.Frame(main_frame, bg="#f0f0f0")
        date_frame1.pack(fill="x")
        tk.Label(date_frame1, text="День:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.day_from = tk.Spinbox(date_frame1, from_=1, to=31, width=4, font=("Arial", 10))
        self.day_from.pack(side="left", padx=(0, 15))
        tk.Label(date_frame1, text="Месяц:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.month_from = tk.Spinbox(date_frame1, from_=1, to=12, width=4, font=("Arial", 10))
        self.month_from.pack(side="left", padx=(0, 15))
        tk.Label(date_frame1, text="Год:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.year_from = tk.Spinbox(date_frame1, from_=2020, to=2030, width=6, font=("Arial", 10))
        self.year_from.pack(side="left")
        
        tk.Label(main_frame, text="Дата окончания:", font=("Arial", 10, "bold"), 
                bg="#f0f0f0", anchor="w").pack(anchor="w", pady=(10, 3))
        date_frame2 = tk.Frame(main_frame, bg="#f0f0f0")
        date_frame2.pack(fill="x")
        tk.Label(date_frame2, text="День:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.day_to = tk.Spinbox(date_frame2, from_=1, to=31, width=4, font=("Arial", 10))
        self.day_to.pack(side="left", padx=(0, 15))
        tk.Label(date_frame2, text="Месяц:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.month_to = tk.Spinbox(date_frame2, from_=1, to=12, width=4, font=("Arial", 10))
        self.month_to.pack(side="left", padx=(0, 15))
        tk.Label(date_frame2, text="Год:", bg="#f0f0f0").pack(side="left", padx=(0, 5))
        self.year_to = tk.Spinbox(date_frame2, from_=2020, to=2030, width=6, font=("Arial", 10))
        self.year_to.pack(side="left")
        
        now = datetime.now()
        self.day_from.delete(0, tk.END)
        self.day_from.insert(0, "1")
        self.month_from.delete(0, tk.END)
        self.month_from.insert(0, str(now.month))
        self.year_from.delete(0, tk.END)
        self.year_from.insert(0, str(now.year))
        self.day_to.delete(0, tk.END)
        self.day_to.insert(0, str(now.day))
        self.month_to.delete(0, tk.END)
        self.month_to.insert(0, str(now.month))
        self.year_to.delete(0, tk.END)
        self.year_to.insert(0, str(now.year))
        
        self.btn_analyze = tk.Button(main_frame, text="Анализировать", command=self.validate_and_analyze,
                                     bg="#4CAF50", fg="white", font=("Arial", 11, "bold"),
                                     relief="flat", pady=10, cursor="hand2")
        self.btn_analyze.pack(fill="x", pady=10)
        
        self.result_text = tk.Text(main_frame, bg="#ffffff", font=("Consolas", 10), 
                                   wrap="word", padx=10, pady=10, height=8, relief="solid", bd=1)
        self.result_text.pack(fill="both", expand=True, pady=(0, 10))
        
        self.save_button = tk.Button(main_frame, text="Сохранить в CSV (Excel)", command=self.save_to_csv,
                                     bg="#2196F3", fg="white", font=("Arial", 11, "bold"),
                                     relief="flat", pady=10, cursor="hand2")
        self.save_button.pack(fill="x", pady=(0, 10))
        
        self.api_frame.pack(fill="x", pady=(10, 0), before=self.date_label)
    
    def validate_and_analyze(self):
        self.btn_analyze.config(state="disabled", text="Анализирую...")
        self.root.update()
        try:
            self.analyze()
        finally:
            self.btn_analyze.config(state="normal", text="Анализировать")
    
    def get_date(self, is_from=True):
        if is_from:
            return f"{int(self.year_from.get()):04d}-{int(self.month_from.get()):02d}-{int(self.day_from.get()):02d}"
        else:
            return f"{int(self.year_to.get()):04d}-{int(self.month_to.get()):02d}-{int(self.day_to.get()):02d}"
    
    def get_demo_data(self):
        clicks = random.randint(10, 5000)
        orders = random.randint(0, int(clicks * 0.3))
        cr = round((orders / clicks) * 100, 2) if clicks > 0 else 0
        return {"clicks": clicks, "orders": orders, "cr": cr}
    
    def analyze(self):
        nm_id = self.entry_nm.get().strip()
        date_from = self.get_date(is_from=True)
        date_to = self.get_date(is_from=False)
        
        if not nm_id:
            messagebox.showwarning("Ошибка", "Введите артикул")
            return
        if not nm_id.isdigit():
            messagebox.showerror("Ошибка", "Артикул должен содержать только цифры")
            return
        if len(nm_id) < 5:
            messagebox.showerror("Ошибка", f"Артикул слишком короткий ({len(nm_id)} символов)\nОбычно артикул WB содержит 6-9 цифр")
            return
        if len(nm_id) > 10:
            messagebox.showerror("Ошибка", f"Артикул слишком длинный ({len(nm_id)} символов)\nМаксимум 10 цифр")
            return
        
        if self.demo_mode.get():
            data = self.get_demo_data()
            mode_name = "Демо-режим (случайные данные)"
            clicks = data["clicks"]
            orders = data["orders"]
            cr = data["cr"]
        else:
            api_key = self.entry_api.get().strip()
            if not api_key:
                messagebox.showerror("Ошибка", "Введите API ключ для работы в основном режиме")
                return
            data = self.get_demo_data()
            clicks = data["clicks"]
            orders = data["orders"]
            cr = data["cr"]
            mode_name = "Основной режим (тестовые данные)"
        
        self.last_result = {
            "Артикул": nm_id,
            "Период с": date_from,
            "Период по": date_to,
            "Клики": clicks,
            "Заказы": orders,
            "CR (%)": cr,
            "Режим": mode_name
        }
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, 
            f"{'='*40}\n"
            f"РЕЗУЛЬТАТЫ АНАЛИЗА\n"
            f"{'='*40}\n\n"
            f"Артикул: {self.last_result['Артикул']}\n"
            f"Период: {date_from} — {date_to}\n"
            f"{'-'*40}\n"
            f"Клики:      {self.last_result['Клики']:,}\n"
            f"Заказы:     {self.last_result['Заказы']:,}\n"
            f"{'-'*40}\n"
            f"CR:         {self.last_result['CR (%)']}%\n"
            f"{'-'*40}\n"
            f"ℹ️ {mode_name}\n"
        )
        
        self.save_button.config(state="normal")
    
    def save_to_csv(self):
        if not self.last_result:
            messagebox.showwarning("Ошибка", "Нет данных для сохранения")
            return
        
        default_name = f"wb_stats_{self.last_result['Артикул']}.csv"
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            initialfile=default_name,
            filetypes=[("CSV файлы", "*.csv"), ("Все файлы", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8-sig') as f:
                formatted_result = {
                    "Артикул": "'" + str(self.last_result["Артикул"]) + "'",
                    "Период с": self.last_result["Период с"],
                    "Период по": self.last_result["Период по"],
                    "Клики": self.last_result["Клики"],
                    "Заказы": self.last_result["Заказы"],
                    "CR": str(self.last_result["CR (%)"]) + "%",
                }
                writer = csv.DictWriter(f, fieldnames=formatted_result.keys(), delimiter=';')
                writer.writeheader()
                writer.writerow(formatted_result)
            messagebox.showinfo("Успех", f"Файл сохранён!\n{file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WBAnalyzer(root)
    root.mainloop()