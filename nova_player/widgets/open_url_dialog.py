"""
Stream & YouTube Video Dialog for Nova Player.
Seamlessly plays YouTube videos (standard, shorts, playlists) and network streams (HLS m3u8, RTSP, RTMP).
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTabWidget, QWidget, QApplication
)
import qtawesome as qta


class OpenUrlDialog(QDialog):
    url_submitted = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Open Web Stream or YouTube Video")
        self.resize(560, 240)
        self.setModal(True)

        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        # Header
        header = QHBoxLayout()
        icon = QLabel()
        icon.setPixmap(qta.icon("fa5b.youtube", color="#ef4444").pixmap(28, 28))
        header.addWidget(icon)

        title = QLabel("Play YouTube or Network Video")
        title.setStyleSheet("font-size: 17px; font-weight: 800; color: #f8fafc;")
        header.addWidget(title)
        header.addStretch()
        layout.addLayout(header)

        desc = QLabel("Enter any YouTube URL (e.g. https://youtu.be/... or watch?v=...) or direct stream URL (m3u8, mp4, rtsp):")
        desc.setStyleSheet("color: #94a3b8; font-size: 13px;")
        desc.setWordWrap(True)
        layout.addWidget(desc)

        # Input Row with Paste Button
        input_row = QHBoxLayout()
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://www.youtube.com/watch?v=... or https://youtu.be/...")
        self.url_input.setFixedHeight(40)
        self.url_input.setStyleSheet("font-size: 13px;")
        self.url_input.returnPressed.connect(self._submit)
        input_row.addWidget(self.url_input, 1)

        paste_btn = QPushButton(" Paste")
        paste_btn.setIcon(qta.icon("fa5s.paste", color="#ffffff"))
        paste_btn.setFixedHeight(40)
        paste_btn.clicked.connect(self._paste_clipboard)
        input_row.addWidget(paste_btn)
        layout.addLayout(input_row)

        # Quick example chips
        chips_row = QHBoxLayout()
        chips_row.addWidget(QLabel("Try sample:"))
        for label, url in [
            ("Big Buck Bunny", "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/1080/Big_Buck_Bunny_1080_10s_5MB.mp4"),
            ("Tears of Steel", "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/TearsOfSteel.mp4"),
        ]:
            chip = QPushButton(label)
            chip.setStyleSheet("font-size: 11px; padding: 4px 8px; border-radius: 4px;")
            chip.clicked.connect(lambda _, u=url: self.url_input.setText(u))
            chips_row.addWidget(chip)
        chips_row.addStretch()
        layout.addLayout(chips_row)

        layout.addSpacing(6)

        # Buttons
        buttons = QHBoxLayout()
        buttons.addStretch()

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedSize(90, 36)
        cancel_btn.clicked.connect(self.reject)
        buttons.addWidget(cancel_btn)

        play_btn = QPushButton("▶ Play Now")
        play_btn.setObjectName("accentButton")
        play_btn.setFixedSize(110, 36)
        play_btn.clicked.connect(self._submit)
        buttons.addWidget(play_btn)

        layout.addLayout(buttons)

    def _paste_clipboard(self):
        text = QApplication.clipboard().text().strip()
        if text:
            self.url_input.setText(text)

    def _submit(self):
        url = self.url_input.text().strip()
        if url:
            if not url.startswith(("http://", "https://", "rtsp://", "rtmp://", "ytdl://")):
                url = "https://" + url
            self.url_submitted.emit(url)
            self.accept()
