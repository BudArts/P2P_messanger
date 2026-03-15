# ui/views/onboarding.py

import flet as ft
from ui.theme import AppTheme


class OnboardingView(ft.Container):
    def __init__(self, on_complete: callable):
        super().__init__()
        self.on_complete = on_complete
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK

        self.name_field = ft.TextField(
            label="Ваше имя",
            hint_text="Как вас будут видеть контакты",
            prefix_icon=ft.icons.PERSON_ROUNDED,
            **AppTheme.input_style(),
            width=320,
        )

        self.passphrase_field = ft.TextField(
            label="Пароль шифрования",
            hint_text="Минимум 8 символов",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.icons.KEY_ROUNDED,
            **AppTheme.input_style(),
            width=320,
        )

        self.confirm_field = ft.TextField(
            label="Подтвердите пароль",
            hint_text="Введите пароль повторно",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.icons.KEY_ROUNDED,
            **AppTheme.input_style(),
            width=320,
        )

        self.error_text = ft.Text("", color=AppTheme.DANGER, size=13)
        self.current_step = 0
        self._build_step_0()

    def _build_step_0(self):
        self.content = ft.Column(
            controls=[
                ft.Container(expand=2),
                ft.Container(
                    content=ft.Icon(
                        ft.icons.SHIELD_ROUNDED,
                        size=100,
                        color=AppTheme.PRIMARY,
                    ),
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Container(height=20),
                ft.Text(
                    "Phantom",
                    size=36,
                    weight=ft.FontWeight.BOLD,
                    color=AppTheme.TEXT_PRIMARY,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=8),
                ft.Text(
                    "Безопасный P2P мессенджер\nбез серверов и посредников",
                    size=15,
                    color=AppTheme.TEXT_SECONDARY,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=16),
                self._feature_item(ft.icons.LOCK_ROUNDED, "Сквозное шифрование"),
                self._feature_item(ft.icons.CLOUD_OFF_ROUNDED, "Без серверов"),
                self._feature_item(ft.icons.VISIBILITY_OFF_ROUNDED, "Полная анонимность"),
                ft.Container(expand=2),
                ft.Container(
                    content=ft.ElevatedButton(
                        "Начать",
                        width=320,
                        height=52,
                        style=AppTheme.button_style(),
                        on_click=lambda _: self._go_step_1(),
                    ),
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Container(height=40),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True,
        )

    def _feature_item(self, icon, text):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Icon(icon, color=AppTheme.PRIMARY, size=20),
                    ft.Text(text, color=AppTheme.TEXT_PRIMARY, size=14),
                ],
                spacing=12,
            ),
            margin=ft.margin.only(top=8),
            padding=ft.padding.symmetric(horizontal=40),
        )

    def _go_step_1(self):
        self.current_step = 1
        self.error_text.value = ""

        self.content = ft.Column(
            controls=[
                ft.Container(expand=1),
                ft.Icon(ft.icons.PERSON_ADD_ROUNDED, size=64, color=AppTheme.PRIMARY),
                ft.Container(height=16),
                ft.Text("Как вас зовут?", size=24,
                        weight=ft.FontWeight.BOLD, color=AppTheme.TEXT_PRIMARY),
                ft.Text("Это имя увидят ваши контакты", size=14,
                        color=AppTheme.TEXT_SECONDARY),
                ft.Container(height=32),
                self.name_field,
                self.error_text,
                ft.Container(expand=1),
                ft.Container(
                    content=ft.ElevatedButton(
                        "Далее",
                        width=320,
                        height=52,
                        style=AppTheme.button_style(),
                        on_click=lambda _: self._validate_name(),
                    ),
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Container(height=40),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
        self.update()

    def _validate_name(self):
        name = self.name_field.value.strip()
        if len(name) < 1:
            self.error_text.value = "Введите имя"
            self.error_text.update()
            return
        self._go_step_2()

    def _go_step_2(self):
        self.current_step = 2
        self.error_text.value = ""

        self.content = ft.Column(
            controls=[
                ft.Container(expand=1),
                ft.Icon(ft.icons.ENHANCED_ENCRYPTION_ROUNDED, size=64,
                        color=AppTheme.PRIMARY),
                ft.Container(height=16),
                ft.Text("Пароль шифрования", size=24,
                        weight=ft.FontWeight.BOLD, color=AppTheme.TEXT_PRIMARY),
                ft.Text(
                    "Этим паролем будут зашифрованы\nвсе ваши данные на устройстве",
                    size=14, color=AppTheme.TEXT_SECONDARY,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=32),
                self.passphrase_field,
                ft.Container(height=8),
                self.confirm_field,
                self.error_text,
                ft.Container(height=16),
                ft.Row(
                    controls=[
                        ft.Icon(ft.icons.WARNING_AMBER_ROUNDED,
                                color=AppTheme.WARNING, size=16),
                        ft.Text("Пароль невозможно восстановить!",
                                color=AppTheme.WARNING, size=12),
                    ],
                    spacing=6,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Container(expand=1),
                ft.Container(
                    content=ft.ElevatedButton(
                        "Создать аккаунт",
                        width=320,
                        height=52,
                        style=AppTheme.button_style(),
                        on_click=lambda _: self._validate_passphrase(),
                    ),
                    alignment=ft.Alignment(0, 0),
                ),
                ft.Container(height=40),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
        self.update()

    def _validate_passphrase(self):
        p1 = self.passphrase_field.value
        p2 = self.confirm_field.value
        if len(p1) < 8:
            self.error_text.value = "Минимум 8 символов"
            self.error_text.update()
            return
        if p1 != p2:
            self.error_text.value = "Пароли не совпадают"
            self.error_text.update()
            return
        self._go_step_3()

    def _go_step_3(self):
        self.current_step = 3
        self.content = ft.Column(
            controls=[
                ft.Container(expand=1),
                ft.ProgressRing(color=AppTheme.PRIMARY, width=48, height=48),
                ft.Container(height=24),
                ft.Text("Генерация ключей...", size=20,
                        weight=ft.FontWeight.BOLD, color=AppTheme.TEXT_PRIMARY),
                ft.Text("Создаём вашу криптографическую\nидентичность",
                        size=14, color=AppTheme.TEXT_SECONDARY,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(expand=1),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
        self.update()

        import time
        import threading

        def generate():
            time.sleep(2)
            if self.on_complete:
                self.on_complete(
                    self.name_field.value.strip(),
                    self.passphrase_field.value,
                )

        threading.Thread(target=generate, daemon=True).start()