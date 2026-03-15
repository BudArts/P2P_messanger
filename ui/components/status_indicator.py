# ui/components/status_indicator.py

import flet as ft
from ui.theme import AppTheme


class StatusIndicator(ft.Container):
    def __init__(self, is_online: bool = False, size: int = 10):
        super().__init__()
        self.is_online = is_online
        self._size = size
        self.width = size
        self.height = size
        self.border_radius = size // 2
        self.bgcolor = AppTheme.ONLINE if is_online else AppTheme.OFFLINE
        self.border = ft.border.all(2, AppTheme.SURFACE_DARK)

    def set_online(self, online: bool):
        self.is_online = online
        self.bgcolor = AppTheme.ONLINE if online else AppTheme.OFFLINE
        self.update()


class EncryptionBadge(ft.Container):
    def __init__(self):
        super().__init__()
        self.content = ft.Row(
            controls=[
                ft.Icon(ft.icons.LOCK_ROUNDED, size=12, color=AppTheme.SUCCESS),
                ft.Text(
                    "end-to-end encrypted",
                    size=11,
                    color=AppTheme.SUCCESS,
                    weight=ft.FontWeight.W_500,
                ),
            ],
            spacing=4,
            alignment=ft.MainAxisAlignment.CENTER,
        )
        self.padding = ft.padding.symmetric(vertical=6, horizontal=12)
        self.border_radius = 20
        self.bgcolor = "#1A69F0AE"
        self.alignment = ft.Alignment(0, 0)


class Avatar(ft.Stack):
    def __init__(
        self,
        name: str,
        size: int = 44,
        is_online: bool = False,
        color: str = None,
    ):
        super().__init__()
        initial = name[0].upper() if name else "?"

        colors = [
            "#EF5350", "#AB47BC", "#5C6BC0",
            "#29B6F6", "#26A69A", "#9CCC65",
            "#FFA726", "#8D6E63",
        ]
        bg_color = color or colors[ord(initial) % len(colors)]

        avatar = ft.CircleAvatar(
            content=ft.Text(
                initial,
                size=size * 0.4,
                weight=ft.FontWeight.BOLD,
                color="#FFFFFF",
            ),
            radius=size / 2,
            bgcolor=bg_color,
        )

        self.status = StatusIndicator(is_online=is_online, size=12)

        self.controls = [
            avatar,
            ft.Container(
                content=self.status,
                right=0,
                bottom=0,
            ),
        ]
        self.width = size
        self.height = size