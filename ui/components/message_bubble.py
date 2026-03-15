# ui/components/message_bubble.py

import flet as ft
import os
from ui.theme import AppTheme

MSG_TEXT = "text"
MSG_IMAGE = "image"
MSG_VOICE = "voice"
MSG_VIDEO = "video"
MSG_FILE = "file"


class _TimeRow(ft.Row):
    def __init__(self, time, is_mine, is_read):
        controls = [
            ft.Text(
                time, size=10,
                color="#99FFFFFF" if is_mine else AppTheme.TEXT_HINT,
            ),
        ]
        if is_mine:
            controls.append(ft.Icon(
                ft.icons.DONE_ALL if is_read else ft.icons.DONE,
                size=14,
                color=AppTheme.ACCENT if is_read else AppTheme.TEXT_HINT,
            ))
        super().__init__(
            controls=controls, spacing=4,
            alignment=ft.MainAxisAlignment.END,
        )


def _bubble_wrapper(content, is_mine, time, is_read, show_tail=True):
    inner = ft.Column(
        controls=[content, _TimeRow(time, is_mine, is_read)],
        spacing=6, tight=True,
    )
    bubble = ft.Container(
        content=inner,
        bgcolor=AppTheme.BUBBLE_MINE if is_mine else AppTheme.BUBBLE_THEIR,
        border_radius=ft.border_radius.only(
            top_left=18, top_right=18,
            bottom_left=18 if is_mine else (4 if show_tail else 18),
            bottom_right=4 if (is_mine and show_tail) else 18,
        ),
        padding=ft.padding.symmetric(horizontal=10, vertical=8),
        margin=ft.margin.only(
            left=60 if is_mine else 8,
            right=8 if is_mine else 60,
            top=2, bottom=2,
        ),
        border=ft.border.all(1, "#1AFFFFFF" if is_mine else "#0DFFFFFF"),
    )
    return ft.Row(
        controls=[bubble],
        alignment=ft.MainAxisAlignment.END if is_mine else ft.MainAxisAlignment.START,
    )


class TextBubble:
    @staticmethod
    def build(text, time, is_mine, is_read=False):
        content = ft.Text(
            text, size=15, color=AppTheme.TEXT_PRIMARY, selectable=True,
        )
        return _bubble_wrapper(content, is_mine, time, is_read)


class ImageBubble:
    @staticmethod
    def build(file_path, time, is_mine, is_read=False,
              caption="", on_tap=None):
        image = ft.Container(
            content=ft.Image(
                src=file_path,
                fit="cover",
            ),
            width=220, height=220,
            border_radius=12,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            on_click=on_tap, ink=True,
        )
        items = [image]
        if caption:
            items.append(ft.Text(caption, size=14, color=AppTheme.TEXT_PRIMARY))
        content = ft.Column(controls=items, spacing=6, tight=True)
        return _bubble_wrapper(content, is_mine, time, is_read)


class VoiceBubble:
    @staticmethod
    def build(duration_sec, time, is_mine, is_read=False,
              file_path="", on_play=None):
        mins = int(duration_sec // 60)
        secs = int(duration_sec % 60)
        duration_text = f"{mins}:{secs:02d}"

        play_btn = ft.IconButton(
            icon=ft.icons.PLAY_ARROW_ROUNDED,
            icon_color=AppTheme.PRIMARY if not is_mine else "#FFFFFF",
            icon_size=28,
            on_click=on_play,
            style=ft.ButtonStyle(
                bgcolor="#1A00BFA5" if not is_mine else "#33FFFFFF",
                shape=ft.CircleBorder(),
                padding=ft.padding.all(0),
            ),
            width=40, height=40,
        )

        import random
        random.seed(hash(file_path) if file_path else 42)
        wave_bars = []
        for i in range(24):
            h = random.randint(4, 20)
            wave_bars.append(ft.Container(
                width=3, height=h, border_radius=2,
                bgcolor=AppTheme.PRIMARY if not is_mine else "#99FFFFFF",
            ))

        waveform = ft.Row(
            controls=wave_bars, spacing=2,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        dur_label = ft.Text(
            duration_text, size=12,
            color="#AAFFFFFF" if is_mine else AppTheme.TEXT_SECONDARY,
        )

        content = ft.Row(
            controls=[
                play_btn,
                ft.Container(width=4),
                ft.Column(controls=[waveform, dur_label], spacing=2, expand=True),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            width=220,
        )
        return _bubble_wrapper(content, is_mine, time, is_read)


class VideoBubble:
    @staticmethod
    def build(duration_sec, time, is_mine, is_read=False,
              thumbnail_path="", on_tap=None):
        mins = int(duration_sec // 60)
        secs = int(duration_sec % 60)
        duration_text = f"{mins}:{secs:02d}"

        if thumbnail_path and os.path.exists(thumbnail_path):
            preview = ft.Image(src=thumbnail_path, fit="cover")
        else:
            preview = ft.Container(bgcolor=AppTheme.SURFACE_LIGHT, expand=True)

        overlay = ft.Stack(
            controls=[
                preview,
                ft.Container(bgcolor="#44000000", expand=True),
                ft.Container(
                    content=ft.Icon(
                        ft.icons.PLAY_CIRCLE_FILLED_ROUNDED,
                        size=48, color="#DDFFFFFF",
                    ),
                    alignment=ft.Alignment(0, 0),
                    expand=True,
                ),
                ft.Container(
                    content=ft.Container(
                        content=ft.Text(
                            duration_text, size=11,
                            color="#FFFFFF", weight=ft.FontWeight.W_500,
                        ),
                        bgcolor="#88000000",
                        border_radius=4,
                        padding=ft.padding.symmetric(horizontal=6, vertical=2),
                    ),
                    alignment=ft.Alignment(1, 1),
                    padding=ft.padding.all(8),
                ),
            ],
        )

        content = ft.Container(
            content=overlay,
            width=220, height=160,
            border_radius=12,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            on_click=on_tap, ink=True,
        )
        return _bubble_wrapper(content, is_mine, time, is_read)


class FileBubble:
    @staticmethod
    def build(file_name, file_size_str, time, is_mine,
              is_read=False, on_tap=None):
        ext = os.path.splitext(file_name)[1].lower()
        icon_map = {
            ".pdf": (ft.icons.PICTURE_AS_PDF_ROUNDED, "#F44336"),
            ".doc": (ft.icons.DESCRIPTION_ROUNDED, "#2196F3"),
            ".docx": (ft.icons.DESCRIPTION_ROUNDED, "#2196F3"),
            ".xls": (ft.icons.TABLE_CHART_ROUNDED, "#4CAF50"),
            ".xlsx": (ft.icons.TABLE_CHART_ROUNDED, "#4CAF50"),
            ".zip": (ft.icons.FOLDER_ZIP_ROUNDED, "#FF9800"),
            ".rar": (ft.icons.FOLDER_ZIP_ROUNDED, "#FF9800"),
            ".txt": (ft.icons.TEXT_SNIPPET_ROUNDED, "#9E9E9E"),
            ".py": (ft.icons.CODE_ROUNDED, "#FFEB3B"),
        }
        icon_data = icon_map.get(ext, (ft.icons.INSERT_DRIVE_FILE_ROUNDED, "#78909C"))

        content = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(icon_data[0], color="#FFFFFF", size=24),
                        width=44, height=44,
                        border_radius=12, bgcolor=icon_data[1],
                        alignment=ft.Alignment(0, 0),
                    ),
                    ft.Container(width=10),
                    ft.Column(
                        controls=[
                            ft.Text(
                                file_name, size=14,
                                color=AppTheme.TEXT_PRIMARY,
                                weight=ft.FontWeight.W_500,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                file_size_str, size=12,
                                color="#AAFFFFFF" if is_mine else AppTheme.TEXT_HINT,
                            ),
                        ],
                        spacing=2, expand=True,
                    ),
                    ft.Icon(ft.icons.DOWNLOAD_ROUNDED,
                            color=AppTheme.TEXT_HINT, size=20),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            width=260,
            on_click=on_tap, ink=True, border_radius=8,
        )
        return _bubble_wrapper(content, is_mine, time, is_read)


class DateSeparator(ft.Container):
    def __init__(self, date_text):
        super().__init__()
        self.content = ft.Container(
            content=ft.Text(
                date_text, size=12,
                color=AppTheme.TEXT_SECONDARY,
                weight=ft.FontWeight.W_500,
            ),
            bgcolor=AppTheme.SURFACE_DARK,
            border_radius=12,
            padding=ft.padding.symmetric(horizontal=12, vertical=4),
        )
        self.alignment = ft.Alignment(0, 0)
        self.margin = ft.margin.symmetric(vertical=12)