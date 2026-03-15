# ui/components/voice_recorder.py

import flet as ft
import threading
import time as time_module
from ui.theme import AppTheme

try:
    import sounddevice as sd
    import numpy as np
    RECORDING_AVAILABLE = True
except ImportError:
    RECORDING_AVAILABLE = False


class VoiceRecorder(ft.Container):
    def __init__(self, on_send=None, on_cancel=None, media_manager=None):
        super().__init__()
        self.on_send_callback = on_send
        self.on_cancel_callback = on_cancel
        self.media_manager = media_manager

        self.is_recording = False
        self._start_time = 0
        self._audio_frames = []
        self._sample_rate = 44100
        self._timer_thread = None
        self._stop_event = threading.Event()

        self.timer_text = ft.Text(
            "0:00", size=18, weight=ft.FontWeight.W_600,
            color=AppTheme.TEXT_PRIMARY,
        )

        self.recording_dot = ft.Container(
            width=10, height=10, border_radius=5,
            bgcolor=AppTheme.DANGER,
            animate=ft.Animation(500, ft.AnimationCurve.EASE_IN_OUT),
        )

        self.wave_dots = ft.Row(
            controls=[
                ft.Container(
                    width=3, height=8 + (i % 4) * 6,
                    border_radius=2, bgcolor=AppTheme.PRIMARY,
                    animate=ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT),
                )
                for i in range(20)
            ],
            spacing=3,
            alignment=ft.MainAxisAlignment.CENTER,
        )

        cancel_btn = ft.IconButton(
            icon=ft.icons.DELETE_ROUNDED,
            icon_color=AppTheme.DANGER, icon_size=28,
            tooltip="Отменить",
            on_click=self._cancel,
            style=ft.ButtonStyle(
                bgcolor="#1AFF5252",
                shape=ft.CircleBorder(),
            ),
        )

        send_btn = ft.IconButton(
            icon=ft.icons.SEND_ROUNDED,
            icon_color="#FFFFFF", icon_size=24,
            tooltip="Отправить",
            on_click=self._send,
            style=ft.ButtonStyle(
                bgcolor=AppTheme.PRIMARY,
                shape=ft.CircleBorder(),
            ),
        )

        self.content = ft.Row(
            controls=[
                cancel_btn,
                ft.Container(width=8),
                self.recording_dot,
                ft.Container(width=8),
                self.timer_text,
                ft.Container(width=8),
                ft.Container(content=self.wave_dots, expand=True),
                ft.Container(width=8),
                send_btn,
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        self.bgcolor = AppTheme.SURFACE_DARK
        self.padding = ft.padding.symmetric(horizontal=12, vertical=8)
        self.visible = False

    def start_recording(self):
        self.is_recording = True
        self.visible = True
        self._start_time = time_module.time()
        self._audio_frames = []
        self._stop_event.clear()
        self.timer_text.value = "0:00"

        try:
            self.update()
        except Exception:
            pass

        self._timer_thread = threading.Thread(target=self._update_timer, daemon=True)
        self._timer_thread.start()

        if RECORDING_AVAILABLE:
            self._record_thread = threading.Thread(target=self._record_audio, daemon=True)
            self._record_thread.start()

        self._animate_waves()

    def _record_audio(self):
        try:
            def callback(indata, frames, time_info, status):
                if self.is_recording:
                    self._audio_frames.append(indata.copy())

            with sd.InputStream(
                samplerate=self._sample_rate,
                channels=1, dtype="int16",
                callback=callback,
            ):
                while self.is_recording and not self._stop_event.is_set():
                    self._stop_event.wait(0.1)
        except Exception as e:
            print(f"Recording error: {e}")

    def _update_timer(self):
        while self.is_recording and not self._stop_event.is_set():
            elapsed = time_module.time() - self._start_time
            mins = int(elapsed // 60)
            secs = int(elapsed % 60)
            self.timer_text.value = f"{mins}:{secs:02d}"
            try:
                self.timer_text.update()
            except Exception:
                break
            self._stop_event.wait(0.5)

    def _animate_waves(self):
        import random

        def animate():
            while self.is_recording and not self._stop_event.is_set():
                for dot in self.wave_dots.controls:
                    dot.height = random.randint(4, 28)
                try:
                    self.wave_dots.update()
                except Exception:
                    break
                self._stop_event.wait(0.2)

            for dot in self.wave_dots.controls:
                dot.height = 4
            try:
                self.wave_dots.update()
            except Exception:
                pass

        threading.Thread(target=animate, daemon=True).start()

    def _stop_recording(self):
        self.is_recording = False
        self._stop_event.set()
        self.visible = False

        file_path = None

        if RECORDING_AVAILABLE and self._audio_frames and self.media_manager:
            audio_data = np.concatenate(self._audio_frames, axis=0)
            media = self.media_manager.save_voice(
                audio_data.tobytes(), self._sample_rate,
            )
            file_path = media.file_path

        try:
            self.update()
        except Exception:
            pass

        return file_path

    def _send(self, e):
        elapsed = time_module.time() - self._start_time
        file_path = self._stop_recording()
        if self.on_send_callback:
            self.on_send_callback(file_path, elapsed)

    def _cancel(self, e):
        self._stop_recording()
        if self.on_cancel_callback:
            self.on_cancel_callback()