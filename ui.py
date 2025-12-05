import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from generator import generate_password
from helpers import TEXTS


class PasswordApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # базовые настройки окна и темы по умолчанию
        ctk.set_appearance_mode("System")      # "Dark" / "Light" / "System"
        ctk.set_default_color_theme("green")   # "blue", "dark-blue", "green"

        self.title("Password Generator")
        self.geometry("400x540")
        self.resizable(False, False)

        # === Переключатель темы ===
        self.theme_var = ctk.StringVar(value="System")
        self.theme_switch = ctk.CTkSegmentedButton(
            self,
            values=["Light", "Dark", "System"],
            variable=self.theme_var,
            command=self.on_theme_change,
        )
        self.theme_switch.pack(pady=(10, 5))

        # === Переключатель языка ===
        self.lang_var = ctk.StringVar(value="RU")
        self.lang_switch = ctk.CTkSegmentedButton(
            self,
            values=["RU", "EN"],
            variable=self.lang_var,
            command=self.on_language_change,
        )
        self.lang_switch.pack(pady=(5, 10))

        # === длина пароля ===
        self.length_label = ctk.CTkLabel(self, text="")
        self.length_label.pack(pady=(5, 5))

        # плейсхолдер зададим стартовый (на русском),
        # при смене языка будем менять, но аккуратно
        self.length_entry = ctk.CTkEntry(self, placeholder_text="Введите длину")
        self.length_entry.pack(pady=(0, 10))

        # === выбор сложности ===
        self.level_label = ctk.CTkLabel(self, text="")
        self.level_label.pack(pady=(10, 5))

        self.level_var = ctk.IntVar(value=1)

        self.level_radio1 = ctk.CTkRadioButton(
            self, text="", variable=self.level_var, value=1
        )
        self.level_radio1.pack(anchor="w", padx=40)

        self.level_radio2 = ctk.CTkRadioButton(
            self, text="", variable=self.level_var, value=2
        )
        self.level_radio2.pack(anchor="w", padx=40)

        self.level_radio3 = ctk.CTkRadioButton(
            self, text="", variable=self.level_var, value=3
        )
        self.level_radio3.pack(anchor="w", padx=40)

        # === ввод количества паролей ===
        self.quantity_label = ctk.CTkLabel(self, text="")
        self.quantity_label.pack(pady=(10, 5))

        self.quantity_entry = ctk.CTkEntry(self, placeholder_text="Введите количество")
        self.quantity_entry.pack(pady=(0, 10))

        # === кнопка генерации ===
        self.generate_button = ctk.CTkButton(
            self,
            text="",
            command=self.on_generate_click,
        )
        self.generate_button.pack(pady=10)

        # === поле вывода паролей ===
        self.output_box = ctk.CTkTextbox(self, width=350, height=200)
        self.output_box.pack(pady=10)
        self.output_box.configure(state="disabled")

        # применяем язык ко всем подписям
        self.apply_language()

    # ================== ЛОГИКА КНОПКИ ==================

    def on_generate_click(self):
        # выбираем язык и тексты для него
        lang = "ru" if self.lang_var.get() == "RU" else "en"
        t = TEXTS[lang]

        # ---- длина пароля ----
        try:
            length = int(self.length_entry.get())
        except ValueError:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_length_nan"],
                icon="warning",
            )
            return

        # ---- количество паролей ----
        try:
            quantity = int(self.quantity_entry.get())
        except ValueError:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_quantity_nan"],
                icon="warning",
            )
            return

        if quantity < 1 or quantity > 99:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_quantity_range"],
                icon="warning",
            )
            return

        # ---- уровень сложности ----
        level = self.level_var.get()

        # ---- проверка минимальной длины для уровня ----
        if level == 1 and length < 1:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_len_lvl1"],
                icon="warning",
            )
            return
        elif level == 2 and length < 2:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_len_lvl2"],
                icon="warning",
            )
            return
        elif level == 3 and length < 3:
            CTkMessagebox(
                title=t["err_title"],
                message=t["err_len_lvl3"],
                icon="warning",
            )
            return

        # ---- генерация и вывод паролей ----
        self.output_box.configure(state="normal")
        self.output_box.delete("1.0", ctk.END)

        for _ in range(quantity):
            pwd = generate_password(length, level)
            self.output_box.insert(ctk.END, pwd + "\n")

        self.output_box.configure(state="disabled")

    # ================== ТЕМА И ЯЗЫК ==================

    def on_theme_change(self, value: str):
        """Переключение темы Light / Dark / System."""
        ctk.set_appearance_mode(value)

    def set_placeholder_if_empty(self, entry: ctk.CTkEntry, text: str):
        """
        Меняет placeholder только если пользователь ещё ничего не вводил.
        Так мы избегаем бага, когда placeholder превращается в обычный текст.
        """
        if entry.get() == "":  # поле реально пустое
            entry.configure(placeholder_text=text)

    def apply_language(self):
        """Применить текущий язык ко всем подписям и placeholder'ам."""
        lang = "ru" if self.lang_var.get() == "RU" else "en"
        t = TEXTS[lang]

        # убираем фокус с полей, чтобы customtkinter корректно обновил плейсхолдеры
        self.focus()

        self.title(t["title"])

        self.length_label.configure(text=t["length_label"])
        self.level_label.configure(text=t["level_label"])

        self.level_radio1.configure(text=t["level_1"])
        self.level_radio2.configure(text=t["level_2"])
        self.level_radio3.configure(text=t["level_3"])

        self.quantity_label.configure(text=t["quantity_label"])

        self.generate_button.configure(text=t["generate_button"])

        # обновляем плейсхолдеры только если пользователь ещё не вводил значений
        self.set_placeholder_if_empty(self.length_entry, t["length_placeholder"])
        self.set_placeholder_if_empty(self.quantity_entry, t["quantity_placeholder"])

    def on_language_change(self, value: str):
        """Обработчик переключения RU / EN."""
        self.lang_var.set(value)
        self.apply_language()
