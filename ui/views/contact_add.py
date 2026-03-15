# ui/views/contact_add.py

import flet as ft
from ui.theme import AppTheme


class ContactAddView(ft.Container):
    def __init__(self, on_back=None, qr_image_bytes=None):
        super().__init__()
        self.on_back = on_back
        self.expand = True
        self.bgcolor = AppTheme.BACKGROUND_DARK
        self.tab_index = 0

        my_qr_content = ft.Column(
            controls=[
                ft.Container(height=20),
                ft.Container(
                    content=ft.Icon(ft.Icons.QR_CODE_2_ROUNDED, size=180,
                                    color=AppTheme.TEXT_PRIMARY),
                    width=240, height=240, bgcolor="#FFFFFF",
                    border_radius=20, alignment=ft.Alignment(0, 0),
                ),
                ft.Container(height=20),
                ft.Text("Ваш QR-код", size=20, weight=ft.FontWeight.BOLD,
                        color=AppTheme.TEXT_PRIMARY,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(height=4),
                ft.Text("Покажите этот код собеседнику,\nчтобы он добавил вас в контакты",
                        size=14, color=AppTheme.TEXT_SECONDARY,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(height=24),
                ft.Row(controls=[
                    ft.Icon(ft.Icons.FINGERPRINT_ROUNDED,
                            color=AppTheme.TEXT_HINT, size=16),
                    ft.Text("ID: a3f8...c2d1", size=12,
                            color=AppTheme.TEXT_HINT),
                ], spacing=6, alignment=ft.MainAxisAlignment.CENTER),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

        scan_content = ft.Column(
            controls=[
                ft.Container(expand=1),
                ft.Container(
                    content=ft.Icon(ft.Icons.CAMERA_ALT_ROUNDED, size=64,
                                    color=AppTheme.TEXT_HINT),
                    width=280, height=280, bgcolor=AppTheme.SURFACE_LIGHT,
                    border_radius=20, alignment=ft.Alignment(0, 0),
                    border=ft.border.all(2, AppTheme.PRIMARY),
                ),
                ft.Container(height=20),
                ft.Text("Наведите камеру на QR-код", size=16,
                        color=AppTheme.TEXT_SECONDARY,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(height=12),
                ft.OutlinedButton(
                    "Вставить из буфера",
                    icon=ft.Icons.CONTENT_PASTE_ROUNDED,
                    style=ft.ButtonStyle(
                        color=AppTheme.PRIMARY,
                        side=ft.BorderSide(1, AppTheme.PRIMARY),
                        shape=ft.RoundedRectangleBorder(radius=12),
                    ),
                ),
                ft.Container(expand=1),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

        self.my_qr_container = ft.Container(
            content=my_qr_content, visible=True, expand=True)
        self.scan_container = ft.Container(
            content=scan_content, visible=False, expand=True)
        self.tabs_content = ft.Stack(
            controls=[self.my_qr_container, self.scan_container], expand=True)

        self.tab_my_qr_text = ft.Text(
            "Мой QR", size=15, weight=ft.FontWeight.W_600,
            color=AppTheme.PRIMARY, text_align=ft.TextAlign.CENTER)
        self.tab_scan_text = ft.Text(
            "Сканировать", size=15, weight=ft.FontWeight.W_500,
            color=AppTheme.TEXT_HINT, text_align=ft.TextAlign.CENTER)

        self.tab_my_qr = ft.Container(
            content=self.tab_my_qr_text, expand=True,
            padding=ft.padding.symmetric(vertical=12),
            border=ft.border.only(bottom=ft.BorderSide(2, AppTheme.PRIMARY)),
            on_click=lambda _: self._switch_tab(0), ink=True)
        self.tab_scan = ft.Container(
            content=self.tab_scan_text, expand=True,
            padding=ft.padding.symmetric(vertical=12),
            border=ft.border.only(bottom=ft.BorderSide(2, "transparent")),
            on_click=lambda _: self._switch_tab(1), ink=True)

        header = ft.Container(
            content=ft.Row(controls=[
                ft.IconButton(icon=ft.Icons.ARROW_BACK_ROUNDED,
                              icon_color=AppTheme.TEXT_PRIMARY,
                              on_click=lambda _: on_back() if on_back else None),
                ft.Text("Добавить контакт", size=20,
                        weight=ft.FontWeight.BOLD, color=AppTheme.TEXT_PRIMARY),
            ]),
            padding=ft.padding.only(left=4, right=16, top=8),
        )

        tab_bar = ft.Row(controls=[self.tab_my_qr, self.tab_scan], spacing=0)

        self.content = ft.Column(
            controls=[header, tab_bar, self.tabs_content],
            spacing=0, expand=True)

    def _switch_tab(self, index):
        self.tab_index = index
        if index == 0:
            self.tab_my_qr.border = ft.border.only(
                bottom=ft.BorderSide(2, AppTheme.PRIMARY))
            self.tab_my_qr_text.color = AppTheme.PRIMARY
            self.tab_my_qr_text.weight = ft.FontWeight.W_600
            self.tab_scan.border = ft.border.only(
                bottom=ft.BorderSide(2, "transparent"))
            self.tab_scan_text.color = AppTheme.TEXT_HINT
            self.tab_scan_text.weight = ft.FontWeight.W_500
        else:
            self.tab_scan.border = ft.border.only(
                bottom=ft.BorderSide(2, AppTheme.PRIMARY))
            self.tab_scan_text.color = AppTheme.PRIMARY
            self.tab_scan_text.weight = ft.FontWeight.W_600
            self.tab_my_qr.border = ft.border.only(
                bottom=ft.BorderSide(2, "transparent"))
            self.tab_my_qr_text.color = AppTheme.TEXT_HINT
            self.tab_my_qr_text.weight = ft.FontWeight.W_500

        self.my_qr_container.visible = index == 0
        self.scan_container.visible = index == 1
        self.update()