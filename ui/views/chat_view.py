# ui/views/chat_view.py

import flet as ft
import os
from datetime import datetime
from ui.theme import AppTheme
from ui.components.message_bubble import (
    TextBubble, ImageBubble, VoiceBubble,
    VideoBubble, FileBubble, DateSeparator,
    MSG_TEXT, MSG_IMAGE, MSG_VOICE, MSG_VIDEO, MSG_FILE,
)
from ui.components.status_indicator import Avatar, EncryptionBadge
from ui.components.attachment_menu import AttachmentMenu
from ui.components.voice_recorder import VoiceRecorder
from ui.components.media_viewer import MediaViewer
from services.media_manager import MediaManager


class ChatView(ft.Container):
    def __init__(
        self,
        page_ref: ft.Page,
        contact_name: str,
        contact_id: str = "",
        is_online: bool = False,
        on_send: callable = None,
        on_back: callable = None,
    ):
        super().__init__()
        self._page_ref = page_ref
        self.contact_name = contact_name
        self.contact_id = contact_id
        self.on_send_callback = on_send
        self.on_back = on_back
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK

        # Медиа-менеджер
        app_dir = os.path.join(os.path.expanduser("~"), ".phantom")
        self.media_manager = MediaManager(app_dir)

        # Текущий режим выбора файла
        self._pick_mode = "file"

        # Статус
        self.status_text = ft.Text(
            "в сети" if is_online else "не в сети", size=12,
            color=AppTheme.ONLINE if is_online else AppTheme.TEXT_HINT,
        )

        # Список сообщений
        self.messages_list = ft.ListView(
            expand=True, spacing=2,
            padding=ft.padding.symmetric(horizontal=4, vertical=8),
            auto_scroll=True,
        )

        # Поле ввода
        self.message_input = ft.TextField(
            hint_text="Сообщение...", expand=True,
            border_radius=24, filled=True,
            fill_color=AppTheme.SURFACE_LIGHT,
            border_color="transparent",
            focused_border_color="transparent",
            text_style=ft.TextStyle(color=AppTheme.TEXT_PRIMARY),
            hint_style=ft.TextStyle(color=AppTheme.TEXT_HINT),
            cursor_color=AppTheme.PRIMARY,
            min_lines=1, max_lines=5, shift_enter=True,
            on_submit=self._send_text,
            on_change=self._on_input_change,
            content_padding=ft.padding.symmetric(horizontal=20, vertical=10),
        )

        # Кнопка отправки / микрофона
        self.send_btn = ft.IconButton(
            icon=ft.icons.MIC_ROUNDED,
            icon_color=AppTheme.PRIMARY, icon_size=24,
            on_click=self._on_mic_or_send,
            tooltip="Голосовое сообщение",
            style=ft.ButtonStyle(
                bgcolor="#1A00BFA5",
                shape=ft.CircleBorder(),
            ),
        )
        self._input_has_text = False

        # Меню вложений
        self.attachment_menu = AttachmentMenu(
            on_photo=self._pick_image,
            on_video=self._pick_video,
            on_file=self._pick_file,
            on_camera=self._on_camera,
            on_close=self._hide_attachment_menu,
        )

        # Диктофон
        self.voice_recorder = VoiceRecorder(
            on_send=self._on_voice_recorded,
            on_cancel=self._on_voice_cancelled,
            media_manager=self.media_manager,
        )

        # Просмотрщик медиа
        self.media_viewer = MediaViewer(on_close=None)

        # ── Диалог выбора файла (замена FilePicker) ──
        self._file_path_field = ft.TextField(
            label="Путь к файлу",
            hint_text=r"C:\Users\...\photo.jpg",
            **AppTheme.input_style(),
            expand=True,
        )

        self._file_dialog = ft.AlertDialog(
            title=ft.Text("Выберите файл", color=AppTheme.TEXT_PRIMARY),
            bgcolor=AppTheme.SURFACE_DARK,
            content=ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Введите путь к файлу:",
                            size=14, color=AppTheme.TEXT_SECONDARY,
                        ),
                        ft.Container(height=8),
                        self._file_path_field,
                    ],
                    tight=True,
                ),
                width=400,
            ),
            actions=[
                ft.TextButton(
                    "Отмена",
                    on_click=self._close_file_dialog,
                    style=ft.ButtonStyle(color=AppTheme.TEXT_HINT),
                ),
                ft.ElevatedButton(
                    "Прикрепить",
                    on_click=self._on_file_path_submitted,
                    style=AppTheme.button_style(),
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

        # App Bar
        app_bar = ft.Container(
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.icons.ARROW_BACK_ROUNDED,
                        icon_color=AppTheme.TEXT_PRIMARY, icon_size=24,
                        on_click=lambda _: self._go_back(),
                    ),
                    Avatar(name=contact_name, size=40, is_online=is_online),
                    ft.Container(width=12),
                    ft.Column(
                        controls=[
                            ft.Text(
                                contact_name, size=17,
                                weight=ft.FontWeight.W_600,
                                color=AppTheme.TEXT_PRIMARY,
                            ),
                            self.status_text,
                        ],
                        spacing=2, expand=True,
                    ),
                    ft.IconButton(
                        icon=ft.icons.PERM_MEDIA_ROUNDED,
                        icon_color=AppTheme.TEXT_SECONDARY,
                        icon_size=22,
                        tooltip="Медиа чата",
                        on_click=lambda _: self._show_chat_media(),
                    ),
                    ft.IconButton(
                        icon=ft.icons.MORE_VERT_ROUNDED,
                        icon_color=AppTheme.TEXT_SECONDARY,
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.only(left=4, right=4, top=8, bottom=8),
            bgcolor=AppTheme.SURFACE_DARK,
        )

        # Нижняя панель ввода
        self.input_bar = ft.Container(
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.icons.ADD_ROUNDED,
                        icon_color=AppTheme.TEXT_HINT, icon_size=26,
                        on_click=lambda _: self._toggle_attachment_menu(),
                        tooltip="Прикрепить",
                    ),
                    self.message_input,
                    self.send_btn,
                ],
                spacing=4,
                vertical_alignment=ft.CrossAxisAlignment.END,
            ),
            padding=ft.padding.only(left=4, right=8, top=6, bottom=6),
            bgcolor=AppTheme.SURFACE_DARK,
        )

        # Главный контент
        chat_column = ft.Column(
            controls=[
                app_bar,
                EncryptionBadge(),
                self.messages_list,
                self.voice_recorder,
                self.attachment_menu,
                self.input_bar,
            ],
            spacing=0, expand=True,
        )

        self.content = ft.Stack(
            controls=[
                chat_column,
                self.media_viewer,
            ],
            expand=True,
        )

    def _go_back(self):
        if self.on_back:
            self.on_back()

    # ── Диалог выбора файла ──

    def _open_file_dialog(self, mode="file"):
        self._pick_mode = mode
        labels = {
            "file": "Выберите файл",
            "image": "Выберите изображение",
            "video": "Выберите видео",
        }
        self._file_dialog.title = ft.Text(
            labels.get(mode, "Выберите файл"),
            color=AppTheme.TEXT_PRIMARY,
        )
        self._file_path_field.value = ""
        self._page_ref.open(self._file_dialog)

    def _close_file_dialog(self, e=None):
        self._page_ref.close(self._file_dialog)

    def _on_file_path_submitted(self, e):
        file_path = self._file_path_field.value.strip()
        if not file_path:
            return

        # Убираем кавычки если есть
        file_path = file_path.strip('"').strip("'")

        if not os.path.exists(file_path):
            self._file_path_field.error_text = "Файл не найден"
            self._file_path_field.update()
            return

        self._page_ref.close(self._file_dialog)

        now = datetime.now().strftime("%H:%M")
        file_name = os.path.basename(file_path)

        try:
            media = self.media_manager.save_file(file_path, file_name)
        except Exception as ex:
            print(f"Error saving file: {ex}")
            return

        if media.media_type == "image" or self._pick_mode == "image":
            self.add_message(
                MSG_IMAGE, time=now, is_mine=True,
                file_path=media.file_path,
                file_name=media.file_name,
            )
        elif media.media_type == "video" or self._pick_mode == "video":
            self.add_message(
                MSG_VIDEO, time=now, is_mine=True,
                file_name=media.file_name,
                duration=media.duration,
            )
        else:
            self.add_message(
                MSG_FILE, time=now, is_mine=True,
                file_name=media.file_name,
                file_size_str=media.size_formatted,
                file_path=media.file_path,
            )

    # ── Ввод и отправка ──

    def _on_input_change(self, e):
        has_text = bool(e.control.value.strip())
        if has_text != self._input_has_text:
            self._input_has_text = has_text
            if has_text:
                self.send_btn.icon = ft.icons.SEND_ROUNDED
                self.send_btn.tooltip = "Отправить"
            else:
                self.send_btn.icon = ft.icons.MIC_ROUNDED
                self.send_btn.tooltip = "Голосовое сообщение"
            self.send_btn.update()

    def _on_mic_or_send(self, e):
        if self._input_has_text:
            self._send_text(e)
        else:
            self._start_voice_recording()

    def _send_text(self, e=None):
        text = self.message_input.value.strip()
        if not text:
            return
        now = datetime.now().strftime("%H:%M")
        self.add_message(MSG_TEXT, time=now, is_mine=True, text=text)
        self.message_input.value = ""
        self.message_input.update()
        self._input_has_text = False
        self.send_btn.icon = ft.icons.MIC_ROUNDED
        self.send_btn.update()
        if self.on_send_callback:
            self.on_send_callback(self.contact_id, text)

    # ── Вложения ──

    def _toggle_attachment_menu(self):
        if self.attachment_menu.visible:
            self.attachment_menu.hide()
        else:
            self.attachment_menu.show()

    def _hide_attachment_menu(self):
        self.attachment_menu.hide()

    def _pick_image(self):
        self.attachment_menu.hide()
        self._open_file_dialog("image")

    def _pick_video(self):
        self.attachment_menu.hide()
        self._open_file_dialog("video")

    def _pick_file(self):
        self.attachment_menu.hide()
        self._open_file_dialog("file")

    def _on_camera(self):
        self.attachment_menu.hide()
        print("Camera — TODO")

    # ── Голосовые ──

    def _start_voice_recording(self):
        self.input_bar.visible = False
        self.input_bar.update()
        self.voice_recorder.start_recording()

    def _on_voice_recorded(self, file_path, duration):
        self.voice_recorder.visible = False
        self.input_bar.visible = True
        try:
            self.voice_recorder.update()
            self.input_bar.update()
        except Exception:
            pass

        now = datetime.now().strftime("%H:%M")
        self.add_message(
            MSG_VOICE, time=now, is_mine=True,
            duration=duration,
            file_path=file_path or "",
        )

    def _on_voice_cancelled(self):
        self.voice_recorder.visible = False
        self.input_bar.visible = True
        try:
            self.voice_recorder.update()
            self.input_bar.update()
        except Exception:
            pass

    # ── Медиа вьювер ──

    def _open_image_viewer(self, file_path, file_name=""):
        self.media_viewer.show_image(file_path, file_name)

    def _show_chat_media(self):
        print("Media gallery — TODO")

    # ── Добавление сообщений ──

    def add_message(self, msg_type=MSG_TEXT, time=None, is_mine=False,
                    is_read=False, text="", file_path="", file_name="",
                    file_size_str="", duration=0, caption=""):
        if not time:
            time = datetime.now().strftime("%H:%M")

        widget = None

        if msg_type == MSG_TEXT:
            widget = TextBubble.build(text, time, is_mine, is_read)

        elif msg_type == MSG_IMAGE:
            widget = ImageBubble.build(
                file_path, time, is_mine, is_read, caption,
                on_tap=lambda _: self._open_image_viewer(file_path, file_name),
            )

        elif msg_type == MSG_VOICE:
            widget = VoiceBubble.build(
                duration, time, is_mine, is_read, file_path,
                on_play=lambda _: self._play_audio(file_path),
            )

        elif msg_type == MSG_VIDEO:
            widget = VideoBubble.build(
                duration, time, is_mine, is_read,
                on_tap=lambda _: print(f"Play video: {file_name}"),
            )

        elif msg_type == MSG_FILE:
            widget = FileBubble.build(
                file_name, file_size_str, time, is_mine, is_read,
                on_tap=lambda _: self._open_file(file_path),
            )

        if widget:
            self.messages_list.controls.append(widget)
            self.messages_list.update()

    def add_date_separator(self, date_text):
        self.messages_list.controls.append(DateSeparator(date_text))
        self.messages_list.update()

    def _play_audio(self, file_path):
        if not file_path or not os.path.exists(file_path):
            print("Audio file not found")
            return
        try:
            audio = ft.Audio(src=file_path, autoplay=True)
            self._page_ref.overlay.append(audio)
            self._page_ref.update()
        except Exception as ex:
            print(f"Audio playback error: {ex}")

    def _open_file(self, file_path):
        if file_path and os.path.exists(file_path):
            try:
                import subprocess, sys
                if sys.platform == "win32":
                    os.startfile(file_path)
                elif sys.platform == "darwin":
                    subprocess.call(["open", file_path])
                else:
                    subprocess.call(["xdg-open", file_path])
            except Exception:
                pass

    def set_online(self, is_online):
        self.status_text.value = "в сети" if is_online else "не в сети"
        self.status_text.color = (
            AppTheme.ONLINE if is_online else AppTheme.TEXT_HINT)
        self.status_text.update()