# ui/components/attachment_menu.py

import flet as ft
from ui.theme import AppTheme


class AttachmentMenu(ft.Container):
    def __init__(self, on_photo=None, on_video=None,
                 on_file=None, on_camera=None, on_close=None):
        super().__init__()
        self.visible = False
        self.expand = False

        items = [
            self._menu_item(ft.icons.IMAGE_ROUNDED, "Фото", "#4CAF50", on_photo),
            self._menu_item(ft.icons.VIDEOCAM_ROUNDED, "Видео", "#FF5722", on_video),
            self._menu_item(ft.icons.INSERT_DRIVE_FILE_ROUNDED, "Файл", "#2196F3", on_file),
            self._menu_item(ft.icons.CAMERA_ALT_ROUNDED, "Камера", "#9C27B0", on_camera),
        ]

        self.content = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Container(
                            width=40, height=4,
                            border_radius=2,
                            bgcolor=AppTheme.TEXT_HINT,
                        ),
                        alignment=ft.Alignment(0, 0),
                        padding=ft.padding.only(top=8, bottom=12),
                        on_click=lambda _: on_close() if on_close else None,
                    ),
                    ft.Row(
                        controls=items,
                        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                    ),
                    ft.Container(height=16),
                ],
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=AppTheme.SURFACE_DARK,
            border_radius=ft.border_radius.only(top_left=20, top_right=20),
            padding=ft.padding.symmetric(horizontal=16, vertical=4),
            border=ft.border.only(
                top=ft.BorderSide(1, "#1AFFFFFF"),
            ),
            animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        )

    def _menu_item(self, icon, label, color, on_tap):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Icon(icon, color="#FFFFFF", size=28),
                        width=56, height=56,
                        border_radius=16, bgcolor=color,
                        alignment=ft.Alignment(0, 0),
                    ),
                    ft.Container(height=8),
                    ft.Text(
                        label, size=12,
                        color=AppTheme.TEXT_SECONDARY,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            on_click=lambda _: on_tap() if on_tap else None,
            ink=True,
            border_radius=12,
            padding=ft.padding.all(8),
        )

    def show(self):
        self.visible = True
        self.update()

    def hide(self):
        self.visible = False
        self.update()