# ui/components/media_viewer.py

import flet as ft
import os
from ui.theme import AppTheme


class MediaViewer(ft.Container):
    def __init__(self, on_close=None):
        super().__init__()
        self.on_close = on_close
        self.expand = True
        self.visible = False
        self.bgcolor = "#F0000000"

        # Используем Container вместо пустого Image
        self.image_container = ft.Container(
            expand=True,
            alignment=ft.Alignment(0, 0),
        )

        self.file_name_text = ft.Text(
            "", size=14, color=AppTheme.TEXT_SECONDARY,
            text_align=ft.TextAlign.CENTER,
        )

        self.file_info_text = ft.Text(
            "", size=12, color=AppTheme.TEXT_HINT,
            text_align=ft.TextAlign.CENTER,
        )

        top_bar = ft.Container(
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.icons.CLOSE_ROUNDED,
                        icon_color="#FFFFFF", icon_size=28,
                        on_click=self._close,
                    ),
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.icons.DOWNLOAD_ROUNDED,
                        icon_color="#FFFFFF", icon_size=24,
                        tooltip="Сохранить",
                    ),
                    ft.IconButton(
                        icon=ft.icons.SHARE_ROUNDED,
                        icon_color="#FFFFFF", icon_size=24,
                        tooltip="Поделиться",
                    ),
                ],
            ),
            padding=ft.padding.symmetric(horizontal=4, vertical=8),
            bgcolor="#80000000",
        )

        bottom_bar = ft.Container(
            content=ft.Column(
                controls=[self.file_name_text, self.file_info_text],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
            ),
            padding=ft.padding.all(16),
            bgcolor="#80000000",
        )

        self.video_overlay = ft.Container(
            content=ft.Icon(
                ft.icons.PLAY_CIRCLE_FILLED_ROUNDED,
                size=72, color="#CCFFFFFF",
            ),
            alignment=ft.Alignment(0, 0),
            visible=False,
            on_click=self._play_video,
        )

        self.content = ft.Stack(
            controls=[
                ft.GestureDetector(
                    content=ft.Container(expand=True),
                    on_tap=self._close,
                ),
                ft.Column(
                    controls=[
                        top_bar,
                        ft.Stack(
                            controls=[self.image_container, self.video_overlay],
                            expand=True,
                        ),
                        bottom_bar,
                    ],
                    spacing=0, expand=True,
                ),
            ],
            expand=True,
        )

    def show_image(self, file_path, file_name="", file_info=""):
        self.image_container.content = ft.Image(
            src=file_path,
            fit="contain",
        )
        self.video_overlay.visible = False
        self.file_name_text.value = file_name or os.path.basename(file_path)
        self.file_info_text.value = file_info
        self.visible = True
        self.update()

    def show_video(self, file_path, file_name="", file_info=""):
        self.image_container.content = None
        self.video_overlay.visible = True
        self.file_name_text.value = file_name or os.path.basename(file_path)
        self.file_info_text.value = file_info
        self.visible = True
        self.update()

    def _close(self, e=None):
        self.visible = False
        self.update()
        if self.on_close:
            self.on_close()

    def _play_video(self, e):
        pass