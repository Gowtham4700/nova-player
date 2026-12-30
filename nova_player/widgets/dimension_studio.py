"""
Video Dimensions, Aspect Ratio, Zoom, Pan, Rotation & Transform Studio for Nova Player.
Fitted 100% within the drawer width with clean grid layouts and ZERO horizontal overflow.
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSlider,
    QComboBox, QRadioButton, QButtonGroup, QGroupBox, QLineEdit,
    QCheckBox, QFrame, QScrollArea, QGridLayout
)
import qtawesome as qta


class DimensionStudioDialog(QWidget):
    def __init__(self, engine, config_manager, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.config = config_manager
        self.setStyleSheet("background: transparent;")

        # Local state
        self.aspect_mode = self.config.get("aspect_ratio", "auto")
        self.custom_aspect = self.config.get("custom_aspect", "16:10")
        self.fit_mode = self.config.get("fit_mode", "fit")
        self.zoom_val = float(self.config.get("zoom", 0.0))
        self.pan_x = float(self.config.get("pan_x", 0.0))
        self.pan_y = float(self.config.get("pan_y", 0.0))
        self.rotation = int(self.config.get("rotate", 0))
        self.flip_h = bool(self.config.get("flip_h", False))
        self.flip_v = bool(self.config.get("flip_v", False))

        self._build_ui()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(14)

        # Header
        header = QHBoxLayout()
        header_icon = QLabel()
        header_icon.setPixmap(qta.icon("fa5s.expand-arrows-alt", color="#8b5cf6").pixmap(20, 20))
        header.addWidget(header_icon)

        title = QLabel("Video Dimensions & Framing")
        title.setStyleSheet("font-size: 16px; font-weight: 700; color: #f8fafc;")
        header.addWidget(title)
        header.addStretch()
        main_layout.addLayout(header)

        # 1. Aspect Ratio Group
        aspect_group = QGroupBox("Aspect Ratio Override")
        ag_layout = QVBoxLayout(aspect_group)
        ag_layout.setSpacing(8)
        ag_layout.setContentsMargins(14, 18, 14, 14)

        self.aspect_btn_group = QButtonGroup(self)
        aspect_options = [
            ("auto", "Auto / Original (Source Default)"),
            ("16:9", "16:9 (Standard Widescreen HD/4K)"),
            ("4:3", "4:3 (Classic TV / Standard Definition)"),
            ("21:9", "21:9 (Ultrawide CinemaScope)"),
            ("1:1", "1:1 (Square Video)"),
            ("custom", "Custom Aspect Ratio")
        ]

        for val, label in aspect_options:
            rb = QRadioButton(label)
            if val == self.aspect_mode:
                rb.setChecked(True)
            self.aspect_btn_group.addButton(rb)
            rb.toggled.connect(lambda checked, v=val: self._on_aspect_selected(v, checked))
            ag_layout.addWidget(rb)

        # Custom ratio row
        cust_row = QHBoxLayout()
        cust_row.setSpacing(8)
        self.custom_input = QLineEdit(self.custom_aspect)
        self.custom_input.setPlaceholderText("e.g. 16:10 or 2.39:1")
        self.custom_input.setEnabled(self.aspect_mode == "custom")
        apply_cust_btn = QPushButton("Apply")
        apply_cust_btn.setFixedWidth(70)
        apply_cust_btn.clicked.connect(self._apply_custom_aspect)
        cust_row.addWidget(self.custom_input, 1)
        cust_row.addWidget(apply_cust_btn)
        ag_layout.addLayout(cust_row)

        main_layout.addWidget(aspect_group)

        # 2. Window Fitting Modes
        fit_group = QGroupBox("Fitting & Scaling Mode")
        fg_layout = QGridLayout(fit_group)
        fg_layout.setSpacing(8)
        fg_layout.setContentsMargins(14, 18, 14, 14)

        self.fit_btn_group = QButtonGroup(self)
        fit_modes = [
            ("fit", "Fit (Letterbox)", 0, 0),
            ("fill", "Fill (Crop)", 0, 1),
            ("stretch", "Stretch to Window", 1, 0),
        ]

        for m_val, m_label, r, c in fit_modes:
            btn = QPushButton(m_label)
            btn.setCheckable(True)
            if self.fit_mode == m_val:
                btn.setChecked(True)
                btn.setObjectName("accentButton")
            self.fit_btn_group.addButton(btn)
            btn.clicked.connect(lambda _, m=m_val: self._on_fit_mode_selected(m))
            if r == 1 and c == 0:
                fg_layout.addWidget(btn, r, c, 1, 2)
            else:
                fg_layout.addWidget(btn, r, c)

        main_layout.addWidget(fit_group)

        # 3. Zoom & Pan
        zoom_group = QGroupBox("Zoom & Pan")
        zg_layout = QVBoxLayout(zoom_group)
        zg_layout.setSpacing(10)
        zg_layout.setContentsMargins(14, 18, 14, 14)

        # Zoom row
        z_row = QHBoxLayout()
        z_row.addWidget(QLabel("Zoom:"))
        self.zoom_slider = QSlider(Qt.Orientation.Horizontal)
        self.zoom_slider.setRange(-100, 200)
        self.zoom_slider.setValue(int(self.zoom_val * 100))
        self.zoom_label = QLabel(self._format_zoom_percent(self.zoom_val))
        self.zoom_label.setStyleSheet("font-weight: 700; color: #a78bfa; min-width: 48px;")
        self.zoom_slider.valueChanged.connect(self._on_zoom_changed)
        z_row.addWidget(self.zoom_slider, 1)
        z_row.addWidget(self.zoom_label)
        zg_layout.addLayout(z_row)

        # Quick zoom buttons (2 rows of 3 buttons)
        qz_grid = QGridLayout()
        qz_grid.setSpacing(6)
        zoom_presets = [
            ("75%", -0.415, 0, 0),
            ("100%", 0.0, 0, 1),
            ("125%", 0.32, 0, 2),
            ("150%", 0.585, 1, 0),
            ("200%", 1.0, 1, 1),
            ("300%", 1.585, 1, 2),
        ]
        for pct_label, val, r, c in zoom_presets:
            btn = QPushButton(pct_label)
            btn.clicked.connect(lambda _, v=val: self._set_zoom_val(v))
            qz_grid.addWidget(btn, r, c)
        zg_layout.addLayout(qz_grid)

        # Pan X
        pan_x_row = QHBoxLayout()
        pan_x_row.addWidget(QLabel("Pan X (Horiz):"))
        self.pan_x_slider = QSlider(Qt.Orientation.Horizontal)
        self.pan_x_slider.setRange(-100, 100)
        self.pan_x_slider.setValue(int(self.pan_x * 100))
        self.pan_x_slider.valueChanged.connect(self._on_pan_changed)
        pan_x_row.addWidget(self.pan_x_slider, 1)
        zg_layout.addLayout(pan_x_row)

        # Pan Y + Center
        pan_y_row = QHBoxLayout()
        pan_y_row.addWidget(QLabel("Pan Y (Vert):"))
        self.pan_y_slider = QSlider(Qt.Orientation.Horizontal)
        self.pan_y_slider.setRange(-100, 100)
        self.pan_y_slider.setValue(int(self.pan_y * 100))
        self.pan_y_slider.valueChanged.connect(self._on_pan_changed)
        pan_y_row.addWidget(self.pan_y_slider, 1)

        center_pan_btn = QPushButton("Center")
        center_pan_btn.setFixedWidth(65)
        center_pan_btn.clicked.connect(self._center_pan)
        pan_y_row.addWidget(center_pan_btn)
        zg_layout.addLayout(pan_y_row)

        main_layout.addWidget(zoom_group)

        # 4. Rotation & Flips
        rot_group = QGroupBox("Orientation & Mirroring")
        rg_layout = QVBoxLayout(rot_group)
        rg_layout.setSpacing(10)
        rg_layout.setContentsMargins(14, 18, 14, 14)

        r_row = QHBoxLayout()
        r_row.addWidget(QLabel("Rotate:"))
        self.rot_btn_group = QButtonGroup(self)
        for deg in [0, 90, 180, 270]:
            btn = QPushButton(f"{deg}°")
            btn.setCheckable(True)
            if deg == self.rotation:
                btn.setChecked(True)
                btn.setObjectName("accentButton")
            self.rot_btn_group.addButton(btn)
            btn.clicked.connect(lambda _, d=deg: self._set_rotation(d))
            r_row.addWidget(btn)
        rg_layout.addLayout(r_row)

        # Vertical stack for checkboxes so they never overflow horizontally
        self.flip_h_check = QCheckBox("Flip Horizontal (Mirror)")
        self.flip_h_check.setChecked(self.flip_h)
        self.flip_h_check.toggled.connect(self._on_flip_changed)
        rg_layout.addWidget(self.flip_h_check)

        self.flip_v_check = QCheckBox("Flip Vertical")
        self.flip_v_check.setChecked(self.flip_v)
        self.flip_v_check.toggled.connect(self._on_flip_changed)
        rg_layout.addWidget(self.flip_v_check)

        main_layout.addWidget(rot_group)

        # 5. Reset All Button
        reset_btn = QPushButton(" Reset Dimensions & Transforms")
        reset_btn.setIcon(qta.icon("fa5s.undo", color="#94a3b8"))
        reset_btn.setFixedHeight(38)
        reset_btn.clicked.connect(self._reset_all)
        main_layout.addWidget(reset_btn)

        main_layout.addStretch()

    def _on_aspect_selected(self, mode, checked):
        if not checked:
            return
        self.aspect_mode = mode
        self.custom_input.setEnabled(mode == "custom")
        if mode != "custom":
            self.engine.set_aspect_ratio(mode)

    def _apply_custom_aspect(self):
        val = self.custom_input.text().strip()
        if val:
            self.custom_aspect = val
            self.engine.set_aspect_ratio("custom", val)

    def _on_fit_mode_selected(self, mode):
        self.fit_mode = mode
        self.engine.set_fit_mode(mode)
        for btn in self.fit_btn_group.buttons():
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

    def _on_zoom_changed(self, val):
        self.zoom_val = val / 100.0
        self.zoom_label.setText(self._format_zoom_percent(self.zoom_val))
        self.engine.set_zoom(self.zoom_val)

    def _set_zoom_val(self, val):
        self.zoom_slider.setValue(int(val * 100))

    def _on_pan_changed(self):
        self.pan_x = self.pan_x_slider.value() / 100.0
        self.pan_y = self.pan_y_slider.value() / 100.0
        self.engine.set_pan(self.pan_x, self.pan_y)

    def _center_pan(self):
        self.pan_x_slider.setValue(0)
        self.pan_y_slider.setValue(0)
        self.engine.set_pan(0.0, 0.0)

    def _set_rotation(self, deg):
        self.rotation = deg
        self.engine.set_rotation(deg)
        for btn in self.rot_btn_group.buttons():
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

    def _on_flip_changed(self):
        self.flip_h = self.flip_h_check.isChecked()
        self.flip_v = self.flip_v_check.isChecked()
        self.engine.set_flip(self.flip_h, self.flip_v)

    def _reset_all(self):
        # Reset aspect to auto
        for btn in self.aspect_btn_group.buttons():
            if btn.text().startswith("Auto"):
                btn.setChecked(True)
                break
        # Reset fit to fit
        self._on_fit_mode_selected("fit")
        for btn in self.fit_btn_group.buttons():
            btn.setChecked(btn.text().startswith("Fit"))
        # Reset zoom & pan
        self.zoom_slider.setValue(0)
        self._center_pan()
        # Reset rotation
        self._set_rotation(0)
        for btn in self.rot_btn_group.buttons():
            btn.setChecked(btn.text() == "0°")
        # Reset flips
        self.flip_h_check.setChecked(False)
        self.flip_v_check.setChecked(False)
        self._on_flip_changed()

    @staticmethod
    def _format_zoom_percent(val):
        pct = int((2 ** val) * 100)
        return f"{pct}%"

    def _on_aspect_selected(self, mode, checked):
        if not checked:
            return
        self.aspect_mode = mode
        self.custom_input.setEnabled(mode == "custom")
        if mode != "custom":
            self.engine.set_aspect_ratio(mode)

    def _apply_custom_aspect(self):
        val = self.custom_input.text().strip()
        if val:
            self.custom_aspect = val
            self.engine.set_aspect_ratio("custom", val)

    def _on_fit_mode_selected(self, mode):
        self.fit_mode = mode
        self.engine.set_fit_mode(mode)
        for btn in self.fit_btn_group.buttons():
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

    def _on_zoom_changed(self, val):
        self.zoom_val = val / 100.0
        self.zoom_label.setText(self._format_zoom_percent(self.zoom_val))
        self.engine.set_zoom(self.zoom_val)

    def _set_zoom_val(self, val):
        self.zoom_slider.setValue(int(val * 100))

    def _on_pan_changed(self):
        self.pan_x = self.pan_x_slider.value() / 100.0
        self.pan_y = self.pan_y_slider.value() / 100.0
        self.engine.set_pan(self.pan_x, self.pan_y)

    def _center_pan(self):
        self.pan_x_slider.setValue(0)
        self.pan_y_slider.setValue(0)

    def _set_rotation(self, deg):
        self.rotation = deg
        self.engine.set_rotation(deg)
        for btn in self.rot_btn_group.buttons():
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

    def _on_flip_changed(self):
        self.flip_h = self.flip_h_check.isChecked()
        self.flip_v = self.flip_v_check.isChecked()
        self.engine.set_flips(self.flip_h, self.flip_v)

    def _reset_all(self):
        self.aspect_mode = "auto"
        self.fit_mode = "fit"
        self.zoom_val = 0.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.rotation = 0
        self.flip_h = False
        self.flip_v = False

        self.zoom_slider.setValue(0)
        self.pan_x_slider.setValue(0)
        self.pan_y_slider.setValue(0)
        self.flip_h_check.setChecked(False)
        self.flip_v_check.setChecked(False)

        for rb in self.aspect_btn_group.buttons():
            if "Auto" in rb.text():
                rb.setChecked(True)
                break

        for btn in self.fit_btn_group.buttons():
            if "Fit Window" in btn.text():
                btn.setChecked(True)
            else:
                btn.setChecked(False)
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

        for btn in self.rot_btn_group.buttons():
            if btn.text() == "0°":
                btn.setChecked(True)
            else:
                btn.setChecked(False)
            btn.setObjectName("accentButton" if btn.isChecked() else "")
            btn.setStyle(btn.style())

        self.engine.set_aspect_ratio("auto")
        self.engine.set_fit_mode("fit")
        self.engine.set_zoom(0.0)
        self.engine.set_pan(0.0, 0.0)
        self.engine.set_rotation(0)
        self.engine.set_flips(False, False)

    @staticmethod
    def _format_zoom_percent(zoom_val):
        pct = int((2 ** zoom_val) * 100)
        return f"{pct}%"
