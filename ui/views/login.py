# ui/views/login.py

import flet as ft
from ui.theme import AppTheme


class LoginView(ft.Container):
    def __init__(self, on_login: callable):
        super().__init__()
        self.on_login = on_login
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK

        self.passphrase_field = ft.TextField(
            label="Пароль",
            hint_text="Введите пароль шифрования",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.Icons.LOCK_ROUNDED,
            on_submit=self._do_login,
            **AppTheme.input_style(),
            width=320,
        )

        self.error_text = ft.Text("", color=AppTheme.DANGER, size=13)
        self.loading = ft.ProgressRing(
            visible=False, color=AppTheme.PRIMARY, width=20, height=20
        )

        self.content = ft.Column(
            controls=[
                ft.Container(expand=2),
                ft.Icon(ft.Icons.SHIELD_ROUNDED, size=80, color=AppTheme.PRIMARY),
                ft.Container(height=12),
                ft.Text("Phantom", size=32, weight=ft.FontWeight.BOLD,
                        color=AppTheme.TEXT_PRIMARY),
                ft.Container(height=4),
                ft.Text("Введите пароль для входа", size=14,
                        color=AppTheme.TEXT_SECONDARY),
                ft.Container(height=40),
                self.passphrase_field,
                self.error_text,
                ft.Container(height=16),
                ft.Container(
                    content=ft.ElevatedButton(
                        "Разблокировать",
                        width=320,
                        height=52,
                        style=AppTheme.button_style(),
                        on_click=self._do_login,
                    ),
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Container(expand=3),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )

    def _do_login(self, e=None):
        pwd = self.passphrase_field.value
        if not pwd:
            self.error_text.value = "Введите пароль"
            self.error_text.update()
            return

        self.error_text.value = ""
        self.update()

        if self.on_login:
            self.on_login(pwd)