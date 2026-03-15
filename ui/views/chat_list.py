# ui/views/chat_list.py

import flet as ft
from ui.theme import AppTheme
from ui.components.status_indicator import Avatar


class ChatListItem(ft.Container):
    def __init__(self, chat_id, name, last_message, time,
                 unread=0, is_online=False, on_tap=None):
        super().__init__()
        self.chat_id = chat_id
        self._name = name

        unread_badge = ft.Container(width=0)
        if unread > 0:
            unread_badge = ft.Container(
                content=ft.Text(
                    str(unread) if unread < 100 else "99+",
                    size=11, color="#FFFFFF", weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
                bgcolor=AppTheme.PRIMARY, border_radius=12,
                width=24 if unread < 10 else 32, height=22,
                alignment=ft.Alignment(0, 0),
            )

        time_text = ft.Text(
            time, size=12,
            color=AppTheme.PRIMARY if unread > 0 else AppTheme.TEXT_HINT,
        )

        self.content = ft.Row(
            controls=[
                Avatar(name=name, size=52, is_online=is_online),
                ft.Container(width=12),
                ft.Column(controls=[
                    ft.Row(controls=[
                        ft.Text(name, size=16, weight=ft.FontWeight.W_600,
                                color=AppTheme.TEXT_PRIMARY, expand=True),
                        time_text,
                    ]),
                    ft.Row(controls=[
                        ft.Text(last_message, size=14,
                                color=AppTheme.TEXT_SECONDARY if unread == 0
                                else AppTheme.TEXT_PRIMARY,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                                expand=True),
                        unread_badge,
                    ]),
                ], spacing=4, expand=True),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        self.padding = ft.padding.symmetric(horizontal=16, vertical=12)
        self.border_radius = 12
        self.ink = True
        self.on_click = on_tap


class ChatListView(ft.Container):
    def __init__(self, on_chat_tap=None, on_add_contact=None, on_settings=None):
        super().__init__()
        self.on_chat_tap = on_chat_tap
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK

        self.search_field = ft.TextField(
            hint_text="Поиск...",
            prefix_icon=ft.icons.SEARCH_ROUNDED,
            border_radius=12, filled=True,
            fill_color=AppTheme.SURFACE_LIGHT,
            border_color="transparent",
            focused_border_color=AppTheme.PRIMARY,
            text_style=ft.TextStyle(color=AppTheme.TEXT_PRIMARY),
            hint_style=ft.TextStyle(color=AppTheme.TEXT_HINT),
            height=44,
            content_padding=ft.padding.symmetric(horizontal=12),
            on_change=self._on_search,
        )

        self.chat_list = ft.ListView(
            spacing=0, padding=ft.padding.only(top=8), expand=True,
        )

        self.empty_state = ft.Column(
            controls=[
                ft.Container(expand=1),
                ft.Icon(ft.icons.FORUM_ROUNDED, size=72, color=AppTheme.TEXT_HINT),
                ft.Container(height=16),
                ft.Text("Пока нет чатов", size=18,
                        color=AppTheme.TEXT_SECONDARY, weight=ft.FontWeight.W_500),
                ft.Text("Добавьте контакт, отсканировав\nQR-код собеседника",
                        size=14, color=AppTheme.TEXT_HINT,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(height=24),
                ft.OutlinedButton(
                    "Добавить контакт",
                    icon=ft.icons.QR_CODE_SCANNER_ROUNDED,
                    style=ft.ButtonStyle(
                        color=AppTheme.PRIMARY,
                        side=ft.BorderSide(1, AppTheme.PRIMARY),
                        shape=ft.RoundedRectangleBorder(radius=12),
                    ),
                    on_click=lambda _: on_add_contact() if on_add_contact else None,
                ),
                ft.Container(expand=1),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            visible=True,
        )

        header = ft.Container(
            content=ft.Row(controls=[
                ft.Text("Phantom", size=24, weight=ft.FontWeight.BOLD,
                        color=AppTheme.TEXT_PRIMARY),
                ft.Container(expand=True),
                ft.IconButton(
                    icon=ft.icons.QR_CODE_SCANNER_ROUNDED,
                    icon_color=AppTheme.TEXT_PRIMARY, icon_size=22,
                    tooltip="Добавить контакт",
                    on_click=lambda _: on_add_contact() if on_add_contact else None,
                ),
                ft.IconButton(
                    icon=ft.icons.SETTINGS_ROUNDED,
                    icon_color=AppTheme.TEXT_PRIMARY, icon_size=22,
                    tooltip="Настройки",
                    on_click=lambda _: on_settings() if on_settings else None,
                ),
            ]),
            padding=ft.padding.only(left=20, right=8, top=8, bottom=4),
        )

        search_container = ft.Container(
            content=self.search_field,
            padding=ft.padding.symmetric(horizontal=16, vertical=4),
        )

        self.tor_status = ft.Container(
            content=ft.Row(controls=[
                ft.Container(width=8, height=8, border_radius=4,
                             bgcolor=AppTheme.SUCCESS),
                ft.Text("Tor подключён", size=12, color=AppTheme.TEXT_SECONDARY),
            ], spacing=6, alignment=ft.MainAxisAlignment.CENTER),
            padding=ft.padding.only(bottom=8),
        )

        self.content = ft.Column(
            controls=[
                header, search_container, self.tor_status,
                ft.Stack(
                    controls=[self.chat_list, self.empty_state],
                    expand=True,
                ),
            ],
            spacing=0, expand=True,
        )

    def set_chats(self, chats):
        self.chat_list.controls.clear()
        if not chats:
            self.empty_state.visible = True
            self.chat_list.visible = False
        else:
            self.empty_state.visible = False
            self.chat_list.visible = True
            for chat in chats:
                item = ChatListItem(
                    chat_id=chat["id"], name=chat["name"],
                    last_message=chat.get("last_message", ""),
                    time=chat.get("time", ""),
                    unread=chat.get("unread", 0),
                    is_online=chat.get("is_online", False),
                    on_tap=lambda e, cid=chat["id"], cname=chat["name"]: (
                        self.on_chat_tap(cid, cname) if self.on_chat_tap else None
                    ),
                )
                self.chat_list.controls.append(item)
        self.update()

    def _on_search(self, e):
        query = e.control.value.lower()
        for item in self.chat_list.controls:
            if isinstance(item, ChatListItem):
                item.visible = query == "" or query in item._name.lower()
        self.chat_list.update()