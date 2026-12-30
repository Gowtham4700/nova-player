"""
Video Equalizer & Color Grading Studio for Nova Player.
Refined dark theme, high contrast, clean typography, and zero light artifacts.
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSlider,
    QGroupBox, QComboBox, QDoubleSpinBox, QScrollArea, QFrame, QListView
)
import qtawesome as qta


class EffectsStudioDialog(QWidget):
    theme_changed = pyqtSignal(str)

    def __init__(self, engine, config_manager, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.config = config_manager
        self.setStyleSheet("background: transparent;")
        self._build_ui()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(14)

        # Header Title
        header = QHBoxLayout()
        header_icon = QLabel()
        header_icon.setPixmap(qta.icon("fa5s.sliders-h", color="#8b5cf6").pixmap(20, 20))
        header.addWidget(header_icon)

        title = QLabel("Video Color & Audio Sync")
        title.setStyleSheet("font-size: 16px; font-weight: 700; color: #f8fafc;")
        header.addWidget(title)
        header.addStretch()
        main_layout.addLayout(header)

        # 1. Video Color Grading Group
        eq_group = QGroupBox("Color Grading & Picture Balance")
        eq_layout = QVBoxLayout(eq_group)
        eq_layout.setSpacing(12)
        eq_layout.setContentsMargins(16, 20, 16, 16)

        self.sliders = {}
        for name, key, r_min, r_max, default, icon_name in [
            ("Brightness", "brightness", -100, 100, 0, "fa5s.sun"),
            ("Contrast", "contrast", -100, 100, 0, "fa5s.adjust"),
            ("Saturation", "saturation", -100, 100, 0, "fa5s.palette"),
            ("Gamma", "gamma", -100, 100, 0, "fa5s.circle"),
            ("Hue", "hue", -180, 180, 0, "fa5s.rainbow"),
        ]:
            row = QHBoxLayout()
            row.setSpacing(10)

            lbl_icon = QLabel()
            lbl_icon.setPixmap(qta.icon(icon_name, color="#94a3b8").pixmap(14, 14))
            row.addWidget(lbl_icon)

            name_lbl = QLabel(name)
            name_lbl.setStyleSheet("font-weight: 600; color: #f1f5f9; font-size: 13px; min-width: 75px;")
            row.addWidget(name_lbl)

            slider = QSlider(Qt.Orientation.Horizontal)
            slider.setRange(r_min, r_max)
            val = int(self.config.get(key, default))
            slider.setValue(val)

            val_lbl = QLabel(f"{val:+d}" if val != 0 else "0")
            val_lbl.setStyleSheet("font-family: monospace; font-size: 12px; font-weight: 700; color: #a78bfa; min-width: 38px;")
            val_lbl.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

            slider.valueChanged.connect(lambda v, k=key, l=val_lbl: self._on_eq_slider(k, v, l))
            row.addWidget(slider, 1)
            row.addWidget(val_lbl)
            eq_layout.addLayout(row)
            self.sliders[key] = (slider, val_lbl)

        reset_eq_btn = QPushButton(" Reset Color Grading to Neutral")
        reset_eq_btn.setIcon(qta.icon("fa5s.undo", color="#94a3b8"))
        reset_eq_btn.clicked.connect(self._reset_eq)
        eq_layout.addWidget(reset_eq_btn)

        main_layout.addWidget(eq_group)

        # 2. Audio Track & Sync Group
        audio_group = QGroupBox("Audio Track & Latency Sync")
        ag_layout = QVBoxLayout(audio_group)
        ag_layout.setSpacing(12)
        ag_layout.setContentsMargins(16, 20, 16, 16)

        # Audio Track Selection
        t_row = QHBoxLayout()
        t_row.addWidget(QLabel("Active Audio Track:"))
        self.audio_combo = QComboBox()
        self.audio_combo.setView(QListView())
        self.refresh_audio_tracks()
        self.audio_combo.currentIndexChanged.connect(self._on_audio_track_selected)
        t_row.addWidget(self.audio_combo, 1)
        ag_layout.addLayout(t_row)

        # Audio Delay Sync
        d_row = QHBoxLayout()
        d_row.addWidget(QLabel("Audio Delay:"))
        self.audio_delay_spin = QDoubleSpinBox()
        self.audio_delay_spin.setRange(-20.0, 20.0)
        self.audio_delay_spin.setSingleStep(0.1)
        self.audio_delay_spin.setDecimals(2)
        self.audio_delay_spin.setSuffix(" s")
        self.audio_delay_spin.setValue(float(self.config.get("audio_delay", 0.0)))
        self.audio_delay_spin.valueChanged.connect(self._on_audio_delay_changed)
        d_row.addWidget(self.audio_delay_spin)

        for lbl, delta in [("-0.1s", -0.1), ("Reset 0s", 0), ("+0.1s", 0.1)]:
            btn = QPushButton(lbl)
            if delta == 0:
                btn.clicked.connect(lambda: self.audio_delay_spin.setValue(0.0))
            else:
                btn.clicked.connect(lambda _, d=delta: self.audio_delay_spin.setValue(round(self.audio_delay_spin.value() + d, 2)))
            d_row.addWidget(btn)
        ag_layout.addLayout(d_row)

        main_layout.addWidget(audio_group)
        main_layout.addStretch()

    def refresh_audio_tracks(self):
        self.audio_combo.blockSignals(True)
        self.audio_combo.clear()
        tracks = self.engine.get_audio_tracks()
        sel_idx = 0
        for i, t in enumerate(tracks):
            label = f"Track {t['id']}: {t['title']} ({t['channels']}ch)"
            self.audio_combo.addItem(label, t['id'])
            if t['selected']:
                sel_idx = i
        if tracks:
            self.audio_combo.setCurrentIndex(sel_idx)
        self.audio_combo.blockSignals(False)

    def _on_audio_track_selected(self, index):
        track_id = self.audio_combo.currentData()
        if track_id is not None:
            self.engine.select_audio_track(track_id)

    def _on_audio_delay_changed(self, val):
        self.engine.adjust_audio_delay(val - float(self.config.get("audio_delay", 0.0)))

    def _on_eq_slider(self, key, val, label):
        label.setText(f"{val:+d}" if val != 0 else "0")
        self.engine.set_equalizer(**{key: val})

    def _reset_eq(self):
        for key in ["brightness", "contrast", "saturation", "gamma", "hue"]:
            slider, label = self.sliders[key]
            slider.setValue(0)
            label.setText("0")
        self.engine.set_equalizer(0, 0, 0, 0, 0)
