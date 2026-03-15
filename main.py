# main.py

import flet as ft
from ui.theme import AppTheme
from ui.views.onboarding import OnboardingView
from ui.views.login import LoginView
from ui.views.chat_list import ChatListView
from ui.views.chat_view import ChatView
from ui.views.contact_add import ContactAddView
from ui.views.settings import SettingsView
from ui.components.message_bubble import (
    MSG_TEXT, MSG_IMAGE, MSG_VOICE, MSG_VIDEO, MSG_FILE,
)


class PhantomApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Phantom"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.theme = AppTheme.get_theme()
        self.page.bgcolor = AppTheme.BACKGROUND_DARK
        self.page.padding = 0
        self.page.spacing = 0

        self.user_name = ""
        self.is_first_launch = True
        self.current_chat_view = None

        self.demo_chats = [
            {
                "id": "alice", "name": "Alice",
                "last_message": "Привет! Как дела? 🔐",
                "time": "14:32", "unread": 2, "is_online": True,
            },
            {
                "id": "bob", "name": "Bob",
                "last_message": "Файл отправлен",
                "time": "12:15", "unread": 0, "is_online": False,
            },
            {
                "id": "charlie", "name": "Charlie",
                "last_message": "Ок, понял",
                "time": "Вчера", "unread": 0, "is_online": False,
            },
            {
                "id": "diana", "name": "Diana",
                "last_message": "🎤 Голосовое сообщение",
                "time": "Вчера", "unread": 5, "is_online": True,
            },
            {
                "id": "eve", "name": "Eve",
                "last_message": "📎 document.pdf",
                "time": "Пн", "unread": 0, "is_online": False,
            },
        ]

        self._start()

    def _start(self):
        if self.is_first_launch:
            self._show_onboarding()
        else:
            self._show_login()

    def _navigate(self, view):
        self.page.controls.clear()
        self.page.controls.append(view)
        self.page.update()

    def _show_onboarding(self):
        self._navigate(OnboardingView(on_complete=self._on_onboarding_complete))

    def _on_onboarding_complete(self, name, passphrase):
        self.user_name = name
        self.is_first_launch = False
        self.page.run_task(self._async_show_chat_list)

    async def _async_show_chat_list(self):
        self._show_chat_list()

    def _show_login(self):
        self._navigate(LoginView(on_login=self._on_login))

    def _on_login(self, passphrase):
        self._show_chat_list()

    def _show_chat_list(self):
        view = ChatListView(
            on_chat_tap=self._open_chat,
            on_add_contact=self._show_add_contact,
            on_settings=self._show_settings,
        )
        self._navigate(view)
        view.set_chats(self.demo_chats)

    def _open_chat(self, chat_id, chat_name):
        is_online = False
        for c in self.demo_chats:
            if c["id"] == chat_id:
                is_online = c.get("is_online", False)
                break

        view = ChatView(
            page_ref=self.page,
            contact_name=chat_name,
            contact_id=chat_id,
            is_online=is_online,
            on_send=self._on_send_message,
            on_back=self._show_chat_list,
        )
        self.current_chat_view = view
        self._navigate(view)

        # Демо-сообщения разных типов
        view.add_date_separator("Сегодня")

        view.add_message(
            MSG_TEXT, time="14:30", is_mine=False,
            text="Привет! 👋",
        )
        view.add_message(
            MSG_TEXT, time="14:31", is_mine=True, is_read=True,
            text="Привет! Как дела?",
        )
        view.add_message(
            MSG_VOICE, time="14:31", is_mine=False,
            duration=12,
        )
        view.add_message(
            MSG_TEXT, time="14:32", is_mine=False,
            text="Отправляю фото с поездки 📸",
        )
        view.add_message(
            MSG_FILE, time="14:33", is_mine=False,
            file_name="отчёт_2024.pdf",
            file_size_str="2.4 МБ",
        )
        view.add_message(
            MSG_TEXT, time="14:34", is_mine=True, is_read=True,
            text="Круто! Скину тоже документ 📎",
        )
        view.add_message(
            MSG_VIDEO, time="14:35", is_mine=True, is_read=True,
            file_name="video.mp4",
            duration=47,
        )

    def _on_send_message(self, contact_id, text):
        print(f"[SEND] to={contact_id}: {text}")

    def _show_add_contact(self):
        self._navigate(ContactAddView(on_back=self._show_chat_list))

    def _show_settings(self):
        self._navigate(SettingsView(
            on_back=self._show_chat_list,
            user_name=self.user_name or "User",
        ))


def main(page: ft.Page):
    PhantomApp(page)


if __name__ == "__main__":
    ft.app(target=main)