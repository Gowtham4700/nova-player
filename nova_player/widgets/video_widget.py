"""
Embedded video rendering viewport using QWindowContainer for rock-solid
single-window MPV embedding on Linux (Wayland / X11), plus modern splash card.
"""

from pathlib import Path
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QWindow
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QFrame, QStackedLayout
)
import qtawesome as qta


class VideoWidget(QWidget):
    single_clicked = pyqtSignal()
    double_clicked = pyqtSignal()
    file_dropped = pyqtSignal(str)
    subtitle_dropped = pyqtSignal(str)
    wheel_scrolled = pyqtSignal(int)
    mouse_moved = pyqtSignal()
    open_file_requested = pyqtSignal()
    open_url_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)
        self.setStyleSheet("background-color: #000000;")

        self.stack = QStackedLayout(self)
        self.stack.setContentsMargins(0, 0, 0, 0)

        # Page 0: Modern Splash Screen (When no media is playing)
        self.splash_widget = QWidget()
        self.splash_widget.setStyleSheet("background-color: #080a10;")
        sp_layout = QVBoxLayout(self.splash_widget)
        sp_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.splash_card = QFrame()
        self.splash_card.setObjectName("splashCard")
        self.splash_card.setFixedSize(500, 270)

        card_layout = QVBoxLayout(self.splash_card)
        card_layout.setContentsMargins(28, 28, 28, 28)
        card_layout.setSpacing(14)
        card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # App Title & Icon
        title_row = QHBoxLayout()
        title_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo = QLabel()
        logo.setPixmap(qta.icon("fa5s.play-circle", color="#ffffff").pixmap(38, 38))
        title_row.addWidget(logo)

        app_title = QLabel("NOVA PLAYER")
        app_title.setStyleSheet("font-size: 26px; font-weight: 800; color: #f8fafc; letter-spacing: 1px;")
        title_row.addWidget(app_title)
        card_layout.addLayout(title_row)

        desc = QLabel("Drag & drop any video or movie file here to start playback")
        desc.setStyleSheet("color: #94a3b8; font-size: 13px;")
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(desc)

        card_layout.addSpacing(6)

        # Buttons Row
        btn_row = QHBoxLayout()
        btn_row.setSpacing(14)

        open_btn = QPushButton(" Open Video File")
        open_btn.setObjectName("accentButton")
        open_btn.setIcon(qta.icon("fa5s.folder-open", color="#ffffff"))
        open_btn.setFixedHeight(46)
        open_btn.clicked.connect(self.open_file_requested.emit)
        btn_row.addWidget(open_btn)

        url_btn = QPushButton(" Stream URL")
        url_btn.setObjectName("trackBtn")
        url_btn.setIcon(qta.icon("fa5s.globe", color="#f8fafc"))
        url_btn.setFixedHeight(46)
        url_btn.clicked.connect(self.open_url_requested.emit)
        btn_row.addWidget(url_btn)

        card_layout.addLayout(btn_row)
        sp_layout.addWidget(self.splash_card)
        self.stack.addWidget(self.splash_widget)

        # Page 1: Native Embedded QWindow for MPV
        self.video_win = QWindow()
        self.video_container = QWidget.createWindowContainer(self.video_win, self)
        self.video_container.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.video_container.setMouseTracking(True)
        self.stack.addWidget(self.video_container)

        # Start on splash screen
        self.stack.setCurrentIndex(0)

    def get_wid(self):
        """Returns the native X11 window ID of the QWindow for MPV embedding."""
        return int(self.video_win.winId())

    def show_video(self):
        self.stack.setCurrentIndex(1)

    def show_splash(self):
        self.stack.setCurrentIndex(0)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        for url in event.mimeData().urls():
            filepath = url.toLocalFile()
            if filepath:
                ext = Path(filepath).suffix.lower()
                if ext in [".srt", ".ass", ".ssa", ".vtt", ".sub"]:
                    self.subtitle_dropped.emit(filepath)
                else:
                    self.file_dropped.emit(filepath)
                break
        event.acceptProposedAction()

    def wheelEvent(self, event):
        delta = event.angleDelta().y()
        if delta > 0:
            self.wheel_scrolled.emit(1)
        elif delta < 0:
            self.wheel_scrolled.emit(-1)
        event.accept()

    def mouseMoveEvent(self, event):
        self.mouse_moved.emit()
        super().mouseMoveEvent(event)
