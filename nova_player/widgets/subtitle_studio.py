"""
Comprehensive Subtitle Studio for Nova Player.
Live visual preview, font customization, custom colors, outlines, shadows,
background boxes, position offsets, and millisecond sync tuning.
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor, QFont, QFontDatabase
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSlider,
    QComboBox, QCheckBox, QGroupBox, QColorDialog, QFileDialog,
    QFrame, QSpinBox, QDoubleSpinBox, QScrollArea, QListView
)
import qtawesome as qta
from ..utils import pick_file_native


class SubtitleStudioDialog(QWidget):
    subtitle_changed = pyqtSignal(dict)  # Emits full styling dict to player engine

    def __init__(self, engine, config_manager, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.config = config_manager
        self.setStyleSheet("background: transparent;")

        # Local state initialized from config
        self.sub_font = self.config.get("sub_font", "Inter")
        self.sub_size = int(self.config.get("sub_font_size", 42))
        self.sub_bold = bool(self.config.get("sub_bold", False))
        self.sub_italic = bool(self.config.get("sub_italic", False))
        self.sub_color = self.config.get("sub_color", "#FFFFFF")
        self.sub_border_color = self.config.get("sub_border_color", "#000000")
        self.sub_border_size = float(self.config.get("sub_border_size", 2.5))
        self.sub_shadow_color = self.config.get("sub_shadow_color", "#80000000")
        self.sub_shadow_offset = float(self.config.get("sub_shadow_offset", 1.5))
        self.sub_back_color = self.config.get("sub_back_color", "#80000000")
        self.sub_box_enabled = bool(self.config.get("sub_box_enabled", False))
        self.sub_margin_y = int(self.config.get("sub_margin_y", 35))
        self.sub_delay = float(self.config.get("sub_delay", 0.0))

        self._build_ui()
        self.update_preview()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(14)

        # Header with presets
        header_layout = QHBoxLayout()
        title_icon = QLabel()
        title_icon.setPixmap(qta.icon("fa5s.closed-captioning", color="#8b5cf6").pixmap(24, 24))
        header_layout.addWidget(title_icon)

        title = QLabel("Subtitle Customization Studio")
        title.setStyleSheet("font-size: 18px; font-weight: 700; color: #f8fafc;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        # Preset Dropdown
        preset_label = QLabel("Preset:")
        header_layout.addWidget(preset_label)
        self.preset_combo = QComboBox()
        self.preset_combo.setView(QListView())
        self.preset_combo.addItems([
            "Select Preset...",
            "Modern Crisp (White & Black Border)",
            "Cinema Gold (Warm Yellow)",
            "Cyber Neon (Cyan Glow)",
            "Accessibility (High Contrast Box)",
            "Minimalist Clean"
        ])
        self.preset_combo.currentIndexChanged.connect(self._apply_preset)
        header_layout.addWidget(self.preset_combo)

        main_layout.addLayout(header_layout)

        # --- LIVE PREVIEW AREA ---
        preview_group = QGroupBox("Live Subtitle Preview")
        preview_layout = QVBoxLayout(preview_group)
        preview_layout.setContentsMargins(12, 12, 12, 12)

        self.preview_frame = QFrame()
        self.preview_frame.setFixedHeight(110)
        self.preview_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #111827, stop:1 #1f2937);
                border-radius: 8px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)
        pf_layout = QVBoxLayout(self.preview_frame)
        pf_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.preview_label = QLabel("The quick brown fox jumps over the lazy dog.\n[00:01:23] Sample Subtitle Line")
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pf_layout.addWidget(self.preview_label)

        preview_layout.addWidget(self.preview_frame)
        main_layout.addWidget(preview_group)

        # --- SCROLLABLE SETTINGS AREA ---
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        scroll_content = QWidget()
        form_layout = QVBoxLayout(scroll_content)
        form_layout.setSpacing(14)

        # 1. Track Selection & External File
        track_group = QGroupBox("Track Management")
        t_layout = QHBoxLayout(track_group)

        self.track_combo = QComboBox()
        self.track_combo.setView(QListView())
        self.refresh_tracks()
        self.track_combo.currentIndexChanged.connect(self._on_track_selected)
        t_layout.addWidget(QLabel("Active Track:"))
        t_layout.addWidget(self.track_combo, 1)

        load_btn = QPushButton("Load External Subtitle (.srt, .ass)...")
        load_btn.setIcon(qta.icon("fa5s.folder-open", color="#ffffff"))
        load_btn.setObjectName("accentButton")
        load_btn.clicked.connect(self._load_external_file)
        t_layout.addWidget(load_btn)

        form_layout.addWidget(track_group)

        # 2. Font & Typography
        font_group = QGroupBox("Font & Typography")
        font_layout = QVBoxLayout(font_group)

        f_row1 = QHBoxLayout()
        f_row1.addWidget(QLabel("Font Family:"))
        self.font_combo = QComboBox()
        self.font_combo.setView(QListView())
        # Populate system fonts
        fonts = sorted(list(set(QFontDatabase.families())))
        common_fonts = ["Inter", "Adwaita Sans", "DejaVu Sans", "Roboto", "Ubuntu", "Arial", "sans-serif"]
        for cf in reversed(common_fonts):
            if cf in fonts:
                fonts.remove(cf)
                fonts.insert(0, cf)
        self.font_combo.addItems(fonts)
        if self.sub_font in fonts:
            self.font_combo.setCurrentText(self.sub_font)
        self.font_combo.currentTextChanged.connect(self._on_font_changed)
        f_row1.addWidget(self.font_combo, 1)

        font_layout.addLayout(f_row1)

        f_row2 = QHBoxLayout()
        f_row2.addWidget(QLabel("Size:"))
        self.size_slider = QSlider(Qt.Orientation.Horizontal)
        self.size_slider.setRange(16, 90)
        self.size_slider.setValue(self.sub_size)
        self.size_label = QLabel(f"{self.sub_size}px")
        self.size_label.setFixedWidth(40)
        self.size_slider.valueChanged.connect(self._on_size_changed)
        f_row2.addWidget(self.size_slider, 1)
        f_row2.addWidget(self.size_label)

        self.bold_check = QCheckBox("Bold")
        self.bold_check.setChecked(self.sub_bold)
        self.bold_check.toggled.connect(self._on_style_toggled)
        f_row2.addWidget(self.bold_check)

        self.italic_check = QCheckBox("Italic")
        self.italic_check.setChecked(self.sub_italic)
        self.italic_check.toggled.connect(self._on_style_toggled)
        f_row2.addWidget(self.italic_check)

        font_layout.addLayout(f_row2)
        form_layout.addWidget(font_group)

        # 3. Colors & Outline
        color_group = QGroupBox("Colors & Borders")
        c_layout = QVBoxLayout(color_group)

        # Text Primary Color
        c_row1 = QHBoxLayout()
        c_row1.addWidget(QLabel("Text Color:"))
        self.color_preview_btn = QPushButton()
        self.color_preview_btn.setFixedSize(50, 26)
        self._update_btn_color(self.color_preview_btn, self.sub_color)
        self.color_preview_btn.clicked.connect(self._pick_text_color)
        c_row1.addWidget(self.color_preview_btn)

        # Swatches
        for col_name, hex_code in [("White", "#FFFFFF"), ("Gold", "#FFD700"), ("Yellow", "#FFFF00"), ("Cyan", "#00FFFF"), ("Coral", "#FF6B6B")]:
            swatch = QPushButton(col_name)
            swatch.setStyleSheet(f"background-color: {hex_code}; color: #000000; font-weight: bold; border-radius: 4px; padding: 4px 8px;")
            swatch.clicked.connect(lambda _, h=hex_code: self._set_text_color(h))
            c_row1.addWidget(swatch)
        c_row1.addStretch()
        c_layout.addLayout(c_row1)

        # Border / Outline
        c_row2 = QHBoxLayout()
        c_row2.addWidget(QLabel("Outline Color:"))
        self.border_btn = QPushButton()
        self.border_btn.setFixedSize(50, 26)
        self._update_btn_color(self.border_btn, self.sub_border_color)
        self.border_btn.clicked.connect(self._pick_border_color)
        c_row2.addWidget(self.border_btn)

        c_row2.addWidget(QLabel("Outline Width:"))
        self.border_size_slider = QSlider(Qt.Orientation.Horizontal)
        self.border_size_slider.setRange(0, 100)  # 0.0 to 10.0
        self.border_size_slider.setValue(int(self.sub_border_size * 10))
        self.border_size_label = QLabel(f"{self.sub_border_size:.1f}px")
        self.border_size_label.setFixedWidth(40)
        self.border_size_slider.valueChanged.connect(self._on_border_size_changed)
        c_row2.addWidget(self.border_size_slider, 1)
        c_row2.addWidget(self.border_size_label)
        c_layout.addLayout(c_row2)

        # Background Box
        c_row3 = QHBoxLayout()
        self.box_check = QCheckBox("Background Box")
        self.box_check.setChecked(self.sub_box_enabled)
        self.box_check.toggled.connect(self._on_box_toggled)
        c_row3.addWidget(self.box_check)

        c_row3.addWidget(QLabel("Box Color:"))
        self.box_color_btn = QPushButton()
        self.box_color_btn.setFixedSize(50, 26)
        self._update_btn_color(self.box_color_btn, self.sub_back_color[:7])
        self.box_color_btn.clicked.connect(self._pick_box_color)
        c_row3.addWidget(self.box_color_btn)
        c_row3.addStretch()
        c_layout.addLayout(c_row3)

        form_layout.addWidget(color_group)

        # 4. Position & Timing Sync
        pos_group = QGroupBox("Position & Sync Offset")
        p_layout = QVBoxLayout(pos_group)

        p_row1 = QHBoxLayout()
        p_row1.addWidget(QLabel("Vertical Margin:"))
        self.margin_slider = QSlider(Qt.Orientation.Horizontal)
        self.margin_slider.setRange(5, 120)
        self.margin_slider.setValue(self.sub_margin_y)
        self.margin_label = QLabel(f"{self.sub_margin_y}px")
        self.margin_label.setFixedWidth(40)
        self.margin_slider.valueChanged.connect(self._on_margin_changed)
        p_row1.addWidget(self.margin_slider, 1)
        p_row1.addWidget(self.margin_label)
        p_layout.addLayout(p_row1)

        # Delay
        p_row2 = QHBoxLayout()
        p_row2.addWidget(QLabel("Timing Delay:"))
        self.delay_spin = QDoubleSpinBox()
        self.delay_spin.setRange(-20.0, 20.0)
        self.delay_spin.setSingleStep(0.1)
        self.delay_spin.setDecimals(2)
        self.delay_spin.setSuffix(" s")
        self.delay_spin.setValue(self.sub_delay)
        self.delay_spin.valueChanged.connect(self._on_delay_changed)
        p_row2.addWidget(self.delay_spin)

        # Quick step buttons
        for lbl, delta in [("-0.5s", -0.5), ("-0.1s", -0.1), ("Reset 0s", 0), ("+0.1s", 0.1), ("+0.5s", 0.5)]:
            step_btn = QPushButton(lbl)
            if delta == 0:
                step_btn.clicked.connect(lambda: self.delay_spin.setValue(0.0))
            else:
                step_btn.clicked.connect(lambda _, d=delta: self.delay_spin.setValue(round(self.delay_spin.value() + d, 2)))
            p_row2.addWidget(step_btn)
        p_layout.addLayout(p_row2)

        form_layout.addWidget(pos_group)

        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll, 1)

        # Footer Actions
        footer = QHBoxLayout()
        reset_btn = QPushButton("Reset Subtitle Styles to Default")
        reset_btn.setIcon(qta.icon("fa5s.undo", color="#94a3b8"))
        reset_btn.clicked.connect(self._reset_defaults)
        footer.addWidget(reset_btn)
        main_layout.addLayout(footer)

    def refresh_tracks(self):
        """Populates subtitle tracks from engine."""
        self.track_combo.blockSignals(True)
        self.track_combo.clear()
        self.track_combo.addItem("Disabled (No Subtitles)", "no")

        tracks = self.engine.get_subtitle_tracks()
        selected_index = 0
        for i, t in enumerate(tracks):
            label = f"Track {t['id']}: {t['title']} ({t['codec']})"
            self.track_combo.addItem(label, t['id'])
            if t['selected']:
                selected_index = i + 1

        self.track_combo.setCurrentIndex(selected_index)
        self.track_combo.blockSignals(False)

    def _on_track_selected(self, index):
        track_id = self.track_combo.currentData()
        if track_id is not None:
            self.engine.select_subtitle_track(track_id)

    def _load_external_file(self):
        file_path = pick_file_native(
            self,
            title="Select Subtitle File",
            file_filter="Subtitles (*.srt, *.ass, *.vtt, *.sub) | *.srt *.ass *.ssa *.vtt *.sub",
            qt_filter="Subtitles (*.srt *.ass *.ssa *.vtt *.sub);;All Files (*.*)"
        )
        if file_path:
            success = self.engine.add_external_subtitle(file_path)
            if success:
                self.refresh_tracks()
                self.apply_to_engine()

    def _update_btn_color(self, btn, hex_color):
        btn.setStyleSheet(f"background-color: {hex_color}; border: 1px solid rgba(255,255,255,0.3); border-radius: 4px;")

    def _pick_text_color(self):
        col = QColorDialog.getColor(QColor(self.sub_color), self, "Select Subtitle Color")
        if col.isValid():
            self._set_text_color(col.name())

    def _set_text_color(self, hex_code):
        self.sub_color = hex_code
        self._update_btn_color(self.color_preview_btn, hex_code)
        self.apply_to_engine()
        self.update_preview()

    def _pick_border_color(self):
        col = QColorDialog.getColor(QColor(self.sub_border_color), self, "Select Outline Color")
        if col.isValid():
            self.sub_border_color = col.name()
            self._update_btn_color(self.border_btn, col.name())
            self.apply_to_engine()
            self.update_preview()

    def _pick_box_color(self):
        col = QColorDialog.getColor(QColor(self.sub_back_color[:7]), self, "Select Box Color")
        if col.isValid():
            self.sub_back_color = f"{col.name()}B0"  # with alpha
            self._update_btn_color(self.box_color_btn, col.name())
            self.apply_to_engine()
            self.update_preview()

    def _on_font_changed(self, font_name):
        self.sub_font = font_name
        self.apply_to_engine()
        self.update_preview()

    def _on_size_changed(self, val):
        self.sub_size = val
        self.size_label.setText(f"{val}px")
        self.apply_to_engine()
        self.update_preview()

    def _on_style_toggled(self):
        self.sub_bold = self.bold_check.isChecked()
        self.sub_italic = self.italic_check.isChecked()
        self.apply_to_engine()
        self.update_preview()

    def _on_border_size_changed(self, val):
        self.sub_border_size = val / 10.0
        self.border_size_label.setText(f"{self.sub_border_size:.1f}px")
        self.apply_to_engine()
        self.update_preview()

    def _on_box_toggled(self, checked):
        self.sub_box_enabled = checked
        self.apply_to_engine()
        self.update_preview()

    def _on_margin_changed(self, val):
        self.sub_margin_y = val
        self.margin_label.setText(f"{val}px")
        self.apply_to_engine()

    def _on_delay_changed(self, val):
        self.sub_delay = val
        self.engine.set_subtitle_style(delay=val)

    def _apply_preset(self, index):
        if index == 1:  # Modern Crisp
            self.sub_font = "Inter"
            self.sub_size = 42
            self.sub_color = "#FFFFFF"
            self.sub_border_color = "#000000"
            self.sub_border_size = 2.5
            self.sub_box_enabled = False
            self.sub_bold = False
        elif index == 2:  # Cinema Gold
            self.sub_font = "Inter"
            self.sub_size = 44
            self.sub_color = "#FFD700"
            self.sub_border_color = "#000000"
            self.sub_border_size = 3.0
            self.sub_box_enabled = False
            self.sub_bold = True
        elif index == 3:  # Cyber Neon
            self.sub_font = "Inter"
            self.sub_size = 44
            self.sub_color = "#00FFFF"
            self.sub_border_color = "#0b192c"
            self.sub_border_size = 3.5
            self.sub_box_enabled = False
            self.sub_bold = True
        elif index == 4:  # Accessibility High Contrast
            self.sub_font = "Inter"
            self.sub_size = 46
            self.sub_color = "#FFFFFF"
            self.sub_border_color = "#000000"
            self.sub_border_size = 1.0
            self.sub_box_enabled = True
            self.sub_back_color = "#000000D0"
            self.sub_bold = True
        elif index == 5:  # Minimalist Clean
            self.sub_font = "Inter"
            self.sub_size = 38
            self.sub_color = "#F8FAFC"
            self.sub_border_color = "#000000"
            self.sub_border_size = 1.5
            self.sub_box_enabled = False
            self.sub_bold = False

        # Update UI controls
        self.font_combo.setCurrentText(self.sub_font)
        self.size_slider.setValue(self.sub_size)
        self.bold_check.setChecked(self.sub_bold)
        self.box_check.setChecked(self.sub_box_enabled)
        self.border_size_slider.setValue(int(self.sub_border_size * 10))
        self._update_btn_color(self.color_preview_btn, self.sub_color)
        self._update_btn_color(self.border_btn, self.sub_border_color)

        self.apply_to_engine()
        self.update_preview()

    def _reset_defaults(self):
        self._apply_preset(1)

    def apply_to_engine(self):
        self.engine.set_subtitle_style(
            font=self.sub_font,
            size=self.sub_size,
            color=self.sub_color,
            border_color=self.sub_border_color,
            border_size=self.sub_border_size,
            shadow_color=self.sub_shadow_color,
            shadow_offset=self.sub_shadow_offset,
            back_color=self.sub_back_color,
            box_enabled=self.sub_box_enabled,
            margin_y=self.sub_margin_y,
            bold=self.sub_bold,
            italic=self.sub_italic,
            delay=self.sub_delay,
        )

    def update_preview(self):
        """Updates the live preview box styling with crisp contrast."""
        box_style = ""
        if self.sub_box_enabled:
            box_style = f"background-color: {self.sub_back_color[:7]}; border-radius: 6px; padding: 6px 14px;"
        else:
            box_style = "background-color: rgba(0, 0, 0, 0.45); border-radius: 6px; padding: 4px 10px;"

        border_w = max(1, int(self.sub_border_size))
        style = f"""
            QLabel {{
                color: {self.sub_color};
                font-family: '{self.sub_font}';
                font-size: {min(24, max(14, int(self.sub_size // 2)))}px;
                font-weight: {'bold' if self.sub_bold else 'normal'};
                font-style: {'italic' if self.sub_italic else 'normal'};
                border: {border_w}px solid {self.sub_border_color[:7]};
                {box_style}
            }}
        """
        self.preview_label.setStyleSheet(style)
