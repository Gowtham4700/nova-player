"""
Redesigned modern prominent control bar for Nova Player.
Tall, comfortable, large timeline scrub slider, big circular play/pause button,
clear timestamps, wide volume controls, and one-click studio triggers.
"""

from PyQt6.QtCore import Qt, pyqtSignal, QPoint, QSize
from PyQt6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QMenu, QWidget
)
import qtawesome as qta
from .modern_slider import ModernSlider


class ControlsBar(QFrame):
    play_pause_clicked = pyqtSignal()
    previous_clicked = pyqtSignal()
    next_clicked = pyqtSignal()
    seek_relative = pyqtSignal(int)  # e.g. -10 or +10
    seek_normalized = pyqtSignal(float)
    volume_changed = pyqtSignal(float)
    speed_changed = pyqtSignal(float)
    subtitles_clicked = pyqtSignal()
    audio_clicked = pyqtSignal()
    quality_clicked = pyqtSignal()
    dimensions_clicked = pyqtSignal()
    playlist_clicked = pyqtSignal()
    fullscreen_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("controlsFrame")
        self.setFixedHeight(115)  # Much taller, comfortable, and prominent!

        self.duration = 0.0
        self.current_time = 0.0
        self.is_playing = False
        self.is_muted = False
        self.previous_volume = 100.0

        self._build_ui()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 10, 24, 14)
        main_layout.setSpacing(10)

        # 1. Timeline Row (Big comfortable seekbar + Timestamps)
        timeline_row = QHBoxLayout()
        timeline_row.setSpacing(14)

        self.cur_time_label = QLabel("00:00:00")
        self.cur_time_label.setStyleSheet("color: #f8fafc; font-size: 14px; font-weight: 700; font-family: monospace;")
        timeline_row.addWidget(self.cur_time_label)

        self.timeline_slider = ModernSlider(Qt.Orientation.Horizontal)
        self.timeline_slider.setObjectName("timelineSlider")
        self.timeline_slider.setRange(0, 1000)
        self.timeline_slider.setFixedHeight(24)
        self.timeline_slider.clicked.connect(self.seek_normalized.emit)
        timeline_row.addWidget(self.timeline_slider, 1)

        self.dur_time_label = QLabel("00:00:00")
        self.dur_time_label.setStyleSheet("color: #94a3b8; font-size: 14px; font-weight: 700; font-family: monospace;")
        timeline_row.addWidget(self.dur_time_label)

        main_layout.addLayout(timeline_row)

        # 2. Main Navigation Controls Row
        ctrl_row = QHBoxLayout()
        ctrl_row.setSpacing(14)

        # --- LEFT GROUP: Volume & Playback Speed ---
        left_group = QHBoxLayout()
        left_group.setSpacing(8)

        self.mute_btn = QPushButton()
        self.mute_btn.setObjectName("iconBtn")
        self.mute_btn.setToolTip("Mute / Unmute (M)")
        self.mute_btn.setIcon(qta.icon("fa5s.volume-up", color="#f8fafc"))
        self.mute_btn.setIconSize(QSize(22, 22))
        self.mute_btn.setFixedSize(42, 42)
        self.mute_btn.clicked.connect(self._toggle_mute)
        left_group.addWidget(self.mute_btn)

        self.vol_slider = ModernSlider(Qt.Orientation.Horizontal)
        self.vol_slider.setFixedWidth(110)
        self.vol_slider.setFixedHeight(22)
        self.vol_slider.setRange(0, 200)
        self.vol_slider.setValue(100)
        self.vol_slider.setToolTip("Volume (Up/Down)")
        self.vol_slider.valueChanged.connect(lambda v: self.volume_changed.emit(float(v)))
        left_group.addWidget(self.vol_slider)

        self.vol_label = QLabel("100%")
        self.vol_label.setStyleSheet("color: #f8fafc; font-size: 13px; font-weight: 600; width: 44px;")
        self.vol_label.setFixedWidth(44)
        left_group.addWidget(self.vol_label)

        # Speed Button (Large badge)
        self.speed_btn = QPushButton("1.0x")
        self.speed_btn.setObjectName("speedBtn")
        self.speed_btn.setToolTip("Playback Speed ([ / ])")
        self.speed_btn.clicked.connect(self._show_speed_menu)
        left_group.addWidget(self.speed_btn)

        ctrl_row.addLayout(left_group)

        # --- CENTER GROUP: Big Circular Play/Pause & Navigation ---
        ctrl_row.addStretch(1)
        center_group = QHBoxLayout()
        center_group.setSpacing(14)

        self.prev_btn = QPushButton()
        self.prev_btn.setObjectName("iconBtn")
        self.prev_btn.setToolTip("Previous Video (P)")
        self.prev_btn.setIcon(qta.icon("fa5s.step-backward", color="#f8fafc"))
        self.prev_btn.setFixedSize(42, 42)
        self.prev_btn.clicked.connect(self.previous_clicked.emit)
        center_group.addWidget(self.prev_btn)

        self.seek_back_btn = QPushButton()
        self.seek_back_btn.setObjectName("iconBtn")
        self.seek_back_btn.setToolTip("Seek -10s (Left Arrow)")
        self.seek_back_btn.setIcon(qta.icon("fa5s.undo", color="#f8fafc"))
        self.seek_back_btn.setFixedSize(42, 42)
        self.seek_back_btn.clicked.connect(lambda: self.seek_relative.emit(-10))
        center_group.addWidget(self.seek_back_btn)

        # Big Glowing Play/Pause Button
        self.play_btn = QPushButton()
        self.play_btn.setObjectName("playBtn")
        self.play_btn.setFixedSize(56, 56)
        self.play_btn.setIcon(qta.icon("fa5s.play", color="#ffffff"))
        self.play_btn.setToolTip("Play / Pause (Space)")
        self.play_btn.clicked.connect(self.play_pause_clicked.emit)
        center_group.addWidget(self.play_btn)

        self.seek_fwd_btn = QPushButton()
        self.seek_fwd_btn.setObjectName("iconBtn")
        self.seek_fwd_btn.setToolTip("Seek +10s (Right Arrow)")
        self.seek_fwd_btn.setIcon(qta.icon("fa5s.redo", color="#f8fafc"))
        self.seek_fwd_btn.setFixedSize(42, 42)
        self.seek_fwd_btn.clicked.connect(lambda: self.seek_relative.emit(10))
        center_group.addWidget(self.seek_fwd_btn)

        self.next_btn = QPushButton()
        self.next_btn.setObjectName("iconBtn")
        self.next_btn.setToolTip("Next Video (N)")
        self.next_btn.setIcon(qta.icon("fa5s.step-forward", color="#f8fafc"))
        self.next_btn.setFixedSize(42, 42)
        self.next_btn.clicked.connect(self.next_clicked.emit)
        center_group.addWidget(self.next_btn)

        ctrl_row.addLayout(center_group)
        ctrl_row.addStretch(1)

        # --- RIGHT GROUP: Track Selectors, Dimensions, Playlist & Fullscreen ---
        right_group = QHBoxLayout()
        right_group.setSpacing(8)

        # Subtitles Track Switcher Button
        self.sub_btn = QPushButton(" Subtitles")
        self.sub_btn.setObjectName("trackBtn")
        self.sub_btn.setIcon(qta.icon("fa5s.closed-captioning", color="#f8fafc"))
        self.sub_btn.setToolTip("Select Subtitle Track / Load File (V)")
        self.sub_btn.clicked.connect(self.subtitles_clicked.emit)
        right_group.addWidget(self.sub_btn)

        # Audio Track Switcher Button
        self.audio_btn = QPushButton(" Audio")
        self.audio_btn.setObjectName("trackBtn")
        self.audio_btn.setIcon(qta.icon("fa5s.headphones", color="#f8fafc"))
        self.audio_btn.setToolTip("Select Audio Track (A)")
        self.audio_btn.clicked.connect(self.audio_clicked.emit)
        right_group.addWidget(self.audio_btn)

        # Video Clarity / Quality Switcher Button (YouTube & Web Streams)
        self.quality_btn = QPushButton(" Clarity")
        self.quality_btn.setObjectName("trackBtn")
        self.quality_btn.setIcon(qta.icon("fa5s.film", color="#f8fafc"))
        self.quality_btn.setToolTip("Video Clarity / Quality Selection (Q)")
        self.quality_btn.clicked.connect(self.quality_clicked.emit)
        right_group.addWidget(self.quality_btn)

        # Video Dimensions Button (Toggles Dimensions Studio Drawer)
        self.dim_btn = QPushButton(" Dimensions")
        self.dim_btn.setObjectName("trackBtn")
        self.dim_btn.setIcon(qta.icon("fa5s.expand-arrows-alt", color="#f8fafc"))
        self.dim_btn.setToolTip("Aspect Ratio, Zoom, Pan & Rotate (D)")
        self.dim_btn.clicked.connect(self.dimensions_clicked.emit)
        right_group.addWidget(self.dim_btn)

        # Playlist Button (Toggles Playlist Drawer)
        self.playlist_btn = QPushButton()
        self.playlist_btn.setObjectName("iconBtn")
        self.playlist_btn.setToolTip("Playlist Queue (L)")
        self.playlist_btn.setIcon(qta.icon("fa5s.list-ul", color="#f8fafc"))
        self.playlist_btn.setFixedSize(42, 42)
        self.playlist_btn.clicked.connect(self.playlist_clicked.emit)
        right_group.addWidget(self.playlist_btn)

        # Fullscreen Button
        self.fs_btn = QPushButton()
        self.fs_btn.setObjectName("iconBtn")
        self.fs_btn.setToolTip("Toggle Fullscreen (F / F11)")
        self.fs_btn.setIcon(qta.icon("fa5s.expand", color="#f8fafc"))
        self.fs_btn.setFixedSize(42, 42)
        self.fs_btn.clicked.connect(self.fullscreen_clicked.emit)
        right_group.addWidget(self.fs_btn)

        ctrl_row.addLayout(right_group)

        main_layout.addLayout(ctrl_row)

    def set_time(self, current_sec):
        self.current_time = current_sec
        self.cur_time_label.setText(self._format_time(current_sec))
        if self.duration > 0 and not getattr(self.timeline_slider, "_is_dragging", False):
            val = int((current_sec / self.duration) * 1000)
            self.timeline_slider.blockSignals(True)
            self.timeline_slider.setValue(val)
            self.timeline_slider.blockSignals(False)

    def set_duration(self, dur_sec):
        self.duration = dur_sec
        self.dur_time_label.setText(self._format_time(dur_sec))
        self.timeline_slider.set_duration(dur_sec)

    def set_play_state(self, is_playing):
        self.is_playing = is_playing
        icon_name = "fa5s.pause" if is_playing else "fa5s.play"
        self.play_btn.setIcon(qta.icon(icon_name, color="#ffffff"))

    def set_volume_display(self, val):
        if not getattr(self.vol_slider, "_is_dragging", False):
            self.vol_slider.blockSignals(True)
            self.vol_slider.setValue(int(val))
            self.vol_slider.blockSignals(False)
        self.vol_label.setText(f"{int(val)}%")

        if val <= 0:
            self.mute_btn.setIcon(qta.icon("fa5s.volume-mute", color="#ef4444"))
        elif val < 80:
            self.mute_btn.setIcon(qta.icon("fa5s.volume-down", color="#f8fafc"))
        else:
            self.mute_btn.setIcon(qta.icon("fa5s.volume-up", color="#f8fafc"))

    def set_speed_display(self, val):
        self.speed_btn.setText(f"{val:.2f}x".rstrip("0").rstrip(".") + "x")

    def set_quality_display(self, short_label):
        self.quality_btn.setText(f" {short_label}")
        self.quality_btn.setToolTip(f"Video Stream Clarity: {short_label} (Q)")

    def _toggle_mute(self):
        curr = self.vol_slider.value()
        if curr > 0:
            self.previous_volume = curr
            self.vol_slider.setValue(0)
            self.volume_changed.emit(0.0)
        else:
            restore_val = getattr(self, "previous_volume", 100.0)
            self.vol_slider.setValue(int(restore_val))
            self.volume_changed.emit(restore_val)

    def _show_speed_menu(self):
        menu = QMenu(self)
        speeds = [0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]
        for s in speeds:
            action = menu.addAction(f"{s:.2f}x".rstrip("0").rstrip(".") + "x")
            action.triggered.connect(lambda _, val=s: self.speed_changed.emit(val))
        menu.exec(self.speed_btn.mapToGlobal(QPoint(0, -menu.sizeHint().height())))

    @staticmethod
    def _format_time(seconds):
        seconds = int(seconds or 0)
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        if h > 0:
            return f"{h:02d}:{m:02d}:{s:02d}"
        return f"{m:02d}:{s:02d}"
