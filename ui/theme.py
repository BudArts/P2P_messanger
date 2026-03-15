# ui/theme.py

import flet as ft


class AppTheme:
    """Централизованная тема приложения"""

    # Цвета
    PRIMARY = "#00BFA5"
    PRIMARY_DARK = "#00897B"
    PRIMARY_LIGHT = "#1DE9B6"
    BACKGROUND_DARK = "#0F1B2D"
    SURFACE_DARK = "#162236"
    SURFACE_LIGHT = "#1B2A41"
    CARD_DARK = "#1E3150"
    ACCENT = "#00E5FF"
    DANGER = "#FF5252"
    SUCCESS = "#69F0AE"
    WARNING = "#FFD740"
    TEXT_PRIMARY = "#FFFFFF"
    TEXT_SECONDARY = "#8899AA"
    TEXT_HINT = "#556677"
    BUBBLE_MINE = "#00796B"
    BUBBLE_THEIR = "#1E3150"
    DIVIDER = "#1E3150"
    ONLINE = "#69F0AE"
    OFFLINE = "#78909C"

    @staticmethod
    def get_theme() -> ft.Theme:
        return ft.Theme(
            color_scheme=ft.ColorScheme(
                primary="#00BFA5",
                on_primary="#FFFFFF",
                primary_container="#004D40",
                secondary="#00E5FF",
                surface="#162236",
                on_surface="#FFFFFF",
                error="#FF5252",
            ),
            text_theme=ft.TextTheme(
                body_large=ft.TextStyle(color="#FFFFFF"),
                body_medium=ft.TextStyle(color="#FFFFFF"),
                body_small=ft.TextStyle(color="#8899AA"),
                title_large=ft.TextStyle(
                    color="#FFFFFF", weight=ft.FontWeight.BOLD
                ),
                label_large=ft.TextStyle(color="#FFFFFF"),
            ),
            use_material3=True,
        )

    @staticmethod
    def input_style() -> dict:
        """Стиль для текстовых полей"""
        return dict(
            border_radius=12,
            filled=True,
            fill_color="#1E3150",
            border_color="transparent",
            focused_border_color="#00BFA5",
            cursor_color="#00BFA5",
            text_style=ft.TextStyle(color="#FFFFFF"),
            label_style=ft.TextStyle(color="#8899AA"),
            hint_style=ft.TextStyle(color="#556677"),
        )

    @staticmethod
    def button_style() -> ft.ButtonStyle:
        """Стиль для основных кнопок"""
        return ft.ButtonStyle(
            bgcolor="#00BFA5",
            color="#FFFFFF",
            shape=ft.RoundedRectangleBorder(radius=12),
            elevation=0,
        )

    @staticmethod
    def card_style() -> dict:
        """Стиль для карточек"""
        return dict(
            bgcolor="#1B2A41",
            border_radius=16,
            padding=ft.padding.all(16),
        )