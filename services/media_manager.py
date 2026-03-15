# services/media_manager.py

import os
import shutil
import uuid
import time
from dataclasses import dataclass
from typing import Optional


@dataclass
class MediaFile:
    """Информация о медиа-файле"""
    file_id: str
    file_path: str
    file_name: str
    file_size: int
    mime_type: str
    media_type: str  # image, video, audio, file
    duration: float = 0  # для audio/video в секундах
    width: int = 0
    height: int = 0

    @property
    def size_formatted(self) -> str:
        size = self.file_size
        for unit in ["Б", "КБ", "МБ", "ГБ"]:
            if size < 1024:
                return f"{size:.1f} {unit}" if size != int(size) else f"{int(size)} {unit}"
            size /= 1024
        return f"{size:.1f} ТБ"

    @property
    def duration_formatted(self) -> str:
        if self.duration <= 0:
            return "0:00"
        mins = int(self.duration // 60)
        secs = int(self.duration % 60)
        return f"{mins}:{secs:02d}"


class MediaManager:
    """Управление медиа-файлами"""

    IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"}
    VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
    AUDIO_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".aac", ".opus"}

    def __init__(self, app_dir: str):
        self.media_dir = os.path.join(app_dir, "media")
        self.voice_dir = os.path.join(self.media_dir, "voice")
        self.images_dir = os.path.join(self.media_dir, "images")
        self.videos_dir = os.path.join(self.media_dir, "videos")
        self.files_dir = os.path.join(self.media_dir, "files")

        for d in [self.voice_dir, self.images_dir, self.videos_dir, self.files_dir]:
            os.makedirs(d, exist_ok=True)

    def detect_media_type(self, file_path: str) -> str:
        ext = os.path.splitext(file_path)[1].lower()
        if ext in self.IMAGE_EXTENSIONS:
            return "image"
        if ext in self.VIDEO_EXTENSIONS:
            return "video"
        if ext in self.AUDIO_EXTENSIONS:
            return "audio"
        return "file"

    def get_mime_type(self, file_path: str) -> str:
        ext = os.path.splitext(file_path)[1].lower()
        mime_map = {
            ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png", ".gif": "image/gif",
            ".webp": "image/webp", ".bmp": "image/bmp",
            ".mp4": "video/mp4", ".avi": "video/avi",
            ".mov": "video/quicktime", ".mkv": "video/x-matroska",
            ".mp3": "audio/mpeg", ".wav": "audio/wav",
            ".ogg": "audio/ogg", ".m4a": "audio/mp4",
            ".pdf": "application/pdf", ".zip": "application/zip",
            ".doc": "application/msword", ".txt": "text/plain",
        }
        return mime_map.get(ext, "application/octet-stream")

    def save_file(self, source_path: str, original_name: str = None) -> MediaFile:
        """Копирует файл в хранилище и возвращает MediaFile"""
        if not original_name:
            original_name = os.path.basename(source_path)

        file_id = str(uuid.uuid4())[:12]
        ext = os.path.splitext(original_name)[1].lower()
        media_type = self.detect_media_type(original_name)

        dir_map = {
            "image": self.images_dir,
            "video": self.videos_dir,
            "audio": self.voice_dir,
            "file": self.files_dir,
        }
        target_dir = dir_map.get(media_type, self.files_dir)
        target_path = os.path.join(target_dir, f"{file_id}{ext}")

        shutil.copy2(source_path, target_path)

        file_size = os.path.getsize(target_path)

        media = MediaFile(
            file_id=file_id,
            file_path=target_path,
            file_name=original_name,
            file_size=file_size,
            mime_type=self.get_mime_type(original_name),
            media_type=media_type,
        )

        # Получаем размеры изображения
        if media_type == "image":
            try:
                from PIL import Image
                with Image.open(target_path) as img:
                    media.width, media.height = img.size
            except Exception:
                pass

        # Получаем длительность аудио
        if media_type == "audio":
            media.duration = self._get_audio_duration(target_path)

        return media

    def save_voice(self, audio_data: bytes, sample_rate: int = 44100) -> MediaFile:
        """Сохраняет голосовое сообщение из сырых данных"""
        import wave

        file_id = str(uuid.uuid4())[:12]
        file_path = os.path.join(self.voice_dir, f"voice_{file_id}.wav")

        with wave.open(file_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(audio_data)

        file_size = os.path.getsize(file_path)
        duration = len(audio_data) / (sample_rate * 2)

        return MediaFile(
            file_id=file_id,
            file_path=file_path,
            file_name=f"voice_{file_id}.wav",
            file_size=file_size,
            mime_type="audio/wav",
            media_type="audio",
            duration=duration,
        )

    def _get_audio_duration(self, file_path: str) -> float:
        try:
            import wave
            with wave.open(file_path, "rb") as wf:
                frames = wf.getnframes()
                rate = wf.getframerate()
                return frames / float(rate) if rate > 0 else 0
        except Exception:
            return 0

    def get_file_icon(self, file_name: str) -> str:
        """Возвращает имя иконки для типа файла"""
        ext = os.path.splitext(file_name)[1].lower()
        icon_map = {
            ".pdf": "picture_as_pdf",
            ".doc": "description", ".docx": "description",
            ".xls": "table_chart", ".xlsx": "table_chart",
            ".ppt": "slideshow", ".pptx": "slideshow",
            ".zip": "folder_zip", ".rar": "folder_zip",
            ".7z": "folder_zip", ".tar": "folder_zip",
            ".txt": "text_snippet",
            ".py": "code", ".js": "code", ".html": "code",
            ".apk": "android", ".exe": "terminal",
        }
        return icon_map.get(ext, "insert_drive_file")