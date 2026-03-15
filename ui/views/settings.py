# ui/views/settings.py

import flet as ft
from ui.theme import AppTheme


class SettingsView(ft.Container):
    def __init__(self, on_back: callable = None, user_name: str = "User"):
        super().__init__()
        self.on_back = on_back
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK

        header = ft.Container(
            content=ft.Row(controls=[
                ft.IconButton(icon=ft.icons.ARROW_BACK_ROUNDED,
                              icon_color=AppTheme.TEXT_PRIMARY,
                              on_click=lambda _: on_back() if on_back else None),
                ft.Text("Настройки", size=20, weight=ft.FontWeight.BOLD,
                        color=AppTheme.TEXT_PRIMARY),
            ]),
            padding=ft.padding.only(left=4, right=16, top=8, bottom=8),
        )

        profile_card = ft.Container(
            content=ft.Row(
                controls=[
                    ft.CircleAvatar(
                        content=ft.Text(user_name[0].upper(), size=24,
                                        weight=ft.FontWeight.BOLD),
                        radius=32, bgcolor=AppTheme.PRIMARY,
                    ),
                    ft.Container(width=16),
                    ft.Column(controls=[
                        ft.Text(user_name, size=18, weight=ft.FontWeight.W_600,
                                color=AppTheme.TEXT_PRIMARY),
                        ft.Text("ID: a3f8...c2d1", size=13,
                                color=AppTheme.TEXT_HINT),
                    ], spacing=4, expand=True),
                    ft.IconButton(icon=ft.icons.EDIT_ROUNDED,
                                  icon_color=AppTheme.TEXT_HINT, icon_size=20),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            **AppTheme.card_style(),
            margin=ft.margin.symmetric(horizontal=16, vertical=8),
        )

        security_section = self._build_section("Безопасность", [
            self._setting_item(ft.icons.LOCK_RESET_ROUNDED,
                               "Сменить пароль", "Пароль шифрования данных"),
            self._setting_item(ft.icons.FINGERPRINT_ROUNDED,
                               "Биометрия", "Разблокировка отпечатком",
                               has_switch=True),
            self._setting_item(ft.icons.TIMER_ROUNDED,
                               "Автоблокировка", "Через 5 минут"),
        ])

        network_section = self._build_section("Сеть", [
            self._setting_item(ft.icons.SHIELD_ROUNDED, "Tor",
                               "Подключён • v0.4.8",
                               icon_color=AppTheme.SUCCESS),
            self._setting_item(ft.icons.LINK_ROUNDED,
                               "Onion адрес", "abc...xyz.onion"),
        ])

        data_section = self._build_section("Данные", [
            self._setting_item(ft.icons.BACKUP_ROUNDED,
                               "Резервная копия",
                               "Экспорт зашифрованных ключей"),
            self._setting_item(ft.icons.DELETE_SWEEP_ROUNDED,
                               "Очистить данные",
                               "Удалить все сообщения", danger=True),
        ])

        about_section = self._build_section("О приложении", [
            self._setting_item(ft.icons.INFO_OUTLINE_ROUNDED,
                               "Версия", "0.1.0-alpha"),
            self._setting_item(ft.icons.CODE_ROUNDED,
                               "Исходный код", "GitHub"),
        ])

        content_list = ft.ListView(
            controls=[profile_card, security_section, network_section,
                      data_section, about_section, ft.Container(height=40)],
            spacing=0, expand=True, padding=ft.padding.only(bottom=20),
        )

        self.content = ft.Column(
            controls=[header, content_list], spacing=0, expand=True,
        )

    def _build_section(self, title: str, items: list) -> ft.Container:
        return ft.Container(
            content=ft.Column(controls=[
                ft.Container(
                    content=ft.Text(
                        title.upper(), size=12,
                        weight=ft.FontWeight.W_600,
                        color=AppTheme.PRIMARY,
                    ),
                    padding=ft.padding.only(left=20, top=20, bottom=8),
                ),
                ft.Container(
                    content=ft.Column(controls=items, spacing=0),
                    bgcolor=AppTheme.CARD_DARK,
                    border_radius=16,
                    padding=ft.padding.symmetric(vertical=4, horizontal=4),
                    margin=ft.margin.symmetric(horizontal=16),
                ),
            ], spacing=0),
        )

    def _setting_item(self, icon, title, subtitle,
                      icon_color=None, has_switch=False, danger=False):
        if has_switch:
            trailing = ft.Switch(value=False, active_color=AppTheme.PRIMARY)
        else:
            trailing = ft.Icon(ft.icons.CHEVRON_RIGHT_ROUNDED,
                               color=AppTheme.TEXT_HINT, size=20)

        actual_color = icon_color or (
            AppTheme.DANGER if danger else AppTheme.TEXT_SECONDARY)

        icon_bg_map = {
            AppTheme.SUCCESS: "#1A69F0AE",
            AppTheme.DANGER: "#1AFF5252",
        }
        icon_bg = icon_bg_map.get(actual_color, "#1A8899AA")

        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(icon, color=actual_color, size=22),
                        width=40, height=40, border_radius=10,
                        bgcolor=icon_bg,
                        alignment=ft.Alignment(0, 0),
                    ),
                    ft.Container(width=12),
                    ft.Column(controls=[
                        ft.Text(title, size=15,
                                color=AppTheme.DANGER if danger
                                else AppTheme.TEXT_PRIMARY,
                                weight=ft.FontWeight.W_500),
                        ft.Text(subtitle, size=12, color=AppTheme.TEXT_HINT),
                    ], spacing=2, expand=True),
                    trailing,
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=12, vertical=10),
            border_radius=12, ink=True,
        )