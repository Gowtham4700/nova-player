"""
Dedicated Settings Dialog for Nova Player.
Themes Gallery (20 distinct Hard, Pretty, and Soft themes),
Full Subtitle Customization Studio, Color Grading & Audio Latency Sync, Playback Preferences,
and Complete Keyboard Shortcuts Guide.
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QDialog, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTabWidget, QScrollArea, QFrame, QGridLayout, QCheckBox, QComboBox,
    QListView, QButtonGroup
)
import qtawesome as qta
from ..theme import THEMES, get_stylesheet
from .subtitle_studio import SubtitleStudioDialog
from .effects_studio import EffectsStudioDialog

CANONICAL_THEME_KEYS = [
    # Hard & Bold
    "super_modern", "stealth_titanium", "industrial_rust", "midnight_oled",
    "tactical_specops", "blood_obsidian", "matrix_terminal", "monaco_gold",
    # Pretty & Aesthetic
    "sakura_rose", "emerald_aurora", "hyper_cyberpunk", "vaporwave_80s",
    "amethyst_royale", "sunset_horizon", "celestial_nebula",
    # Soft & Pastel
    "nordic_frost", "matcha_cream", "pastel_lavender", "peach_mochi", "minimalist_slate"
]


class SettingsDialog(QDialog):
    theme_changed = pyqtSignal(str)

    def __init__(self, config_manager, engine, parent=None, initial_tab=0):
        super().__init__(parent)
        self.config = config_manager
        self.engine = engine
        self.active_category_filter = "All"
        self.setWindowTitle("Nova Player — Settings & Preferences")
        self.resize(840, 680)
        self.setModal(True)

        # Apply current stylesheet directly to this dialog
        curr_theme = self.config.get("theme_name", "super_modern")
        self.setStyleSheet(get_stylesheet(curr_theme))

        self._build_ui(initial_tab)

    def _build_ui(self, initial_tab=0):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(14)

        # Header
        header = QHBoxLayout()
        header_icon = QLabel()
        header_icon.setPixmap(qta.icon("fa5s.cog", color="#8b5cf6").pixmap(24, 24))
        header.addWidget(header_icon)

        title = QLabel("Settings & Customization")
        title.setStyleSheet("font-size: 18px; font-weight: 800; color: #f8fafc;")
        header.addWidget(title)
        header.addStretch()

        close_top = QPushButton()
        close_top.setObjectName("iconBtn")
        close_top.setIcon(qta.icon("fa5s.times", color="#94a3b8"))
        close_top.clicked.connect(self.accept)
        header.addWidget(close_top)
        main_layout.addLayout(header)

        # Tabs
        self.tabs = QTabWidget()

        # Tab 0: Themes & Appearance
        self.theme_tab_widget = self._build_theme_tab()
        self.tabs.addTab(self.theme_tab_widget, qta.icon("fa5s.paint-brush", color="#ffffff"), " Appearance & Themes")

        # Tab 1: Comprehensive Subtitle Customization Studio
        self.sub_studio = SubtitleStudioDialog(self.engine, self.config, self)
        self.tabs.addTab(self.sub_studio, qta.icon("fa5s.closed-captioning", color="#ffffff"), " Subtitles Studio")

        # Tab 2: Color Grading & Audio Latency Sync
        self.effects_studio = EffectsStudioDialog(self.engine, self.config, self)
        self.tabs.addTab(self.effects_studio, qta.icon("fa5s.sliders-h", color="#ffffff"), " Color & Audio Sync")

        # Tab 3: Playback & Behavior
        self.tabs.addTab(self._build_playback_tab(), qta.icon("fa5s.play", color="#ffffff"), " Playback & Behavior")

        # Tab 4: Keyboard Shortcuts
        self.tabs.addTab(self._build_shortcuts_tab(), qta.icon("fa5s.keyboard", color="#ffffff"), " Keyboard Shortcuts")

        if 0 <= initial_tab < self.tabs.count():
            self.tabs.setCurrentIndex(initial_tab)

        main_layout.addWidget(self.tabs, 1)

        # Footer
        footer = QHBoxLayout()
        footer.addStretch()
        done_btn = QPushButton("Done")
        done_btn.setObjectName("accentButton")
        done_btn.setFixedSize(110, 36)
        done_btn.clicked.connect(self.accept)
        footer.addWidget(done_btn)
        main_layout.addLayout(footer)

    def set_tab(self, index):
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)

    def _build_theme_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(12)

        desc = QLabel("Personalize Nova Player with 20 handcrafted themes across Hard, Pretty, and Soft aesthetics:")
        desc.setStyleSheet("color: #94a3b8; font-size: 13px;")
        layout.addWidget(desc)

        # Category Filter Pills
        filter_row = QHBoxLayout()
        filter_row.setSpacing(8)

        categories = [
            ("All", f"All Themes ({len(CANONICAL_THEME_KEYS)})"),
            ("Hard & Bold", "Hard & Bold (8)"),
            ("Pretty & Aesthetic", "Pretty & Aesthetic (7)"),
            ("Soft & Pastel", "Soft & Pastel (5)"),
        ]

        self.filter_btn_group = QButtonGroup(self)
        for cat_id, cat_label in categories:
            f_btn = QPushButton(cat_label)
            f_btn.setCheckable(True)
            if cat_id == self.active_category_filter:
                f_btn.setChecked(True)
                f_btn.setObjectName("accentButton")
            self.filter_btn_group.addButton(f_btn)
            f_btn.clicked.connect(lambda _, c=cat_id: self._filter_themes(c))
            filter_row.addWidget(f_btn)

        filter_row.addStretch()
        layout.addLayout(filter_row)

        # Scrollable Grid of Theme Cards
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        grid_widget = QWidget()
        grid = QGridLayout(grid_widget)
        grid.setSpacing(12)

        curr_theme = self.config.get("theme_name", "super_modern")
        # Map aliases if present
        if curr_theme in ["masculine", "rusty", "feminine", "beautiful", "glowing", "cyber_violet"]:
            alias_map = {
                "masculine": "stealth_titanium", "rusty": "industrial_rust",
                "feminine": "sakura_rose", "beautiful": "emerald_aurora",
                "glowing": "hyper_cyberpunk", "cyber_violet": "amethyst_royale"
            }
            curr_theme = alias_map.get(curr_theme, curr_theme)

        row = 0
        col = 0
        for key in CANONICAL_THEME_KEYS:
            t = THEMES[key]
            if self.active_category_filter != "All" and t.get("category") != self.active_category_filter:
                continue

            card = QFrame()
            card.setObjectName("themeCard")
            is_active = (key == curr_theme)
            border_style = f"2px solid {t['accent']}" if is_active else f"1px solid {t['border']}"

            card.setStyleSheet(f"""
                QFrame#themeCard {{
                    background-color: {t['bg_card']};
                    border: {border_style};
                    border-radius: 12px;
                    padding: 12px;
                }}
                QFrame#themeCard:hover {{
                    border: 2px solid {t['accent_hover']};
                }}
            """)

            c_layout = QVBoxLayout(card)
            c_layout.setSpacing(8)

            # Palette Preview Strip
            palette_strip = QHBoxLayout()
            palette_strip.setSpacing(4)
            for c_hex in t.get("preview_colors", [t["bg_dark"], t["bg_surface"], t["accent"]]):
                p_box = QFrame()
                p_box.setFixedHeight(14)
                p_box.setStyleSheet(f"background-color: {c_hex}; border-radius: 3px;")
                palette_strip.addWidget(p_box)
            c_layout.addLayout(palette_strip)

            # Theme Name & Category Badge Row
            title_row = QHBoxLayout()
            name_lbl = QLabel(t["name"])
            name_lbl.setStyleSheet(f"font-size: 15px; font-weight: 800; color: {t['text_primary']};")
            title_row.addWidget(name_lbl)
            title_row.addStretch()

            cat_badge = QLabel(t.get("category", "").upper())
            cat_badge.setStyleSheet(f"""
                font-size: 10px;
                font-weight: 700;
                color: {t['accent_hover']};
                background-color: rgba(255, 255, 255, 0.06);
                border: 1px solid {t['border']};
                border-radius: 4px;
                padding: 2px 6px;
            """)
            title_row.addWidget(cat_badge)
            c_layout.addLayout(title_row)

            # Description
            desc_lbl = QLabel(t.get("description", ""))
            desc_lbl.setStyleSheet(f"font-size: 12px; color: {t['text_secondary']};")
            desc_lbl.setWordWrap(True)
            c_layout.addWidget(desc_lbl)

            # Action Button
            select_btn = QPushButton("Active (Current)" if is_active else "Apply Theme")
            if is_active:
                select_btn.setObjectName("accentButton")
            select_btn.clicked.connect(lambda _, k=key: self._on_theme_picked(k))
            c_layout.addWidget(select_btn)

            grid.addWidget(card, row, col)
            col += 1
            if col >= 2:
                col = 0
                row += 1

        scroll.setWidget(grid_widget)
        layout.addWidget(scroll, 1)
        return widget

    def _filter_themes(self, category):
        self.active_category_filter = category
        self.tabs.removeTab(0)
        self.theme_tab_widget = self._build_theme_tab()
        self.tabs.insertTab(0, self.theme_tab_widget, qta.icon("fa5s.paint-brush", color="#ffffff"), " Appearance & Themes")
        self.tabs.setCurrentIndex(0)

    def _on_theme_picked(self, theme_key):
        self.config.set("theme_name", theme_key)
        self.theme_changed.emit(theme_key)
        new_sheet = get_stylesheet(theme_key)
        self.setStyleSheet(new_sheet)

        # Refresh theme tab to reflect updated active state
        self.tabs.removeTab(0)
        self.theme_tab_widget = self._build_theme_tab()
        self.tabs.insertTab(0, self.theme_tab_widget, qta.icon("fa5s.paint-brush", color="#ffffff"), " Appearance & Themes")
        self.tabs.setCurrentIndex(0)

    def _build_playback_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(14)

        card = QFrame()
        card.setStyleSheet("background-color: rgba(0, 0, 0, 0.25); border-radius: 10px; padding: 14px;")
        c_layout = QVBoxLayout(card)
        c_layout.setSpacing(12)

        # Resume playback checkbox
        resume_check = QCheckBox("Remember & automatically resume playback position")
        resume_check.setChecked(bool(self.config.get("resume_playback", True)))
        resume_check.toggled.connect(lambda v: self.config.set("resume_playback", v))
        c_layout.addWidget(resume_check)

        # Auto-hide timeout
        ah_row = QHBoxLayout()
        ah_row.addWidget(QLabel("Controls Auto-Hide Timeout:"))
        ah_combo = QComboBox()
        ah_combo.setView(QListView())
        ah_combo.addItem("2 Seconds", 2000)
        ah_combo.addItem("3.5 Seconds (Default)", 3500)
        ah_combo.addItem("5 Seconds", 5000)
        ah_combo.addItem("Never Auto-Hide", 99999999)
        curr_ah = self.config.get("auto_hide_delay_ms", 3500)
        idx = ah_combo.findData(curr_ah)
        if idx >= 0:
            ah_combo.setCurrentIndex(idx)
        ah_combo.currentIndexChanged.connect(lambda: self.config.set("auto_hide_delay_ms", ah_combo.currentData()))
        ah_row.addWidget(ah_combo, 1)
        c_layout.addLayout(ah_row)

        # Default Aspect Ratio
        ar_row = QHBoxLayout()
        ar_row.addWidget(QLabel("Default Video Aspect Ratio:"))
        ar_combo = QComboBox()
        ar_combo.setView(QListView())
        ar_combo.addItem("Auto (Source Original)", "auto")
        ar_combo.addItem("16:9 (Standard Widescreen)", "16:9")
        ar_combo.addItem("4:3 (Classic TV)", "4:3")
        ar_combo.addItem("21:9 (Ultrawide Cinema)", "21:9")
        curr_ar = self.config.get("aspect_ratio", "auto")
        idx_ar = ar_combo.findData(curr_ar)
        if idx_ar >= 0:
            ar_combo.setCurrentIndex(idx_ar)
        ar_combo.currentIndexChanged.connect(lambda: self.config.set("aspect_ratio", ar_combo.currentData()))
        ar_row.addWidget(ar_combo, 1)
        c_layout.addLayout(ar_row)

        # Default Video Clarity (YouTube & Web Streams)
        clarity_row = QHBoxLayout()
        clarity_row.addWidget(QLabel("Default Video Clarity (Streams):"))
        clarity_combo = QComboBox()
        clarity_combo.setView(QListView())
        clarity_combo.addItem("Auto (Best Available)", "auto")
        clarity_combo.addItem("4K (2160p Ultra HD)", "2160")
        clarity_combo.addItem("2K (1440p Quad HD)", "1440")
        clarity_combo.addItem("1080p (Full HD)", "1080")
        clarity_combo.addItem("720p (HD)", "720")
        clarity_combo.addItem("480p (Standard Definition)", "480")
        clarity_combo.addItem("360p (Medium Definition)", "360")
        clarity_combo.addItem("240p (Low Definition)", "240")
        clarity_combo.addItem("144p (Data Saver)", "144")
        curr_q = self.config.get("youtube_quality", "1080")
        idx_q = clarity_combo.findData(curr_q)
        if idx_q >= 0:
            clarity_combo.setCurrentIndex(idx_q)
        clarity_combo.currentIndexChanged.connect(lambda: self.engine.set_quality(clarity_combo.currentData()))
        clarity_row.addWidget(clarity_combo, 1)
        c_layout.addLayout(clarity_row)

        layout.addWidget(card)
        layout.addStretch()
        return widget

    def _build_shortcuts_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        content = QWidget()
        c_layout = QVBoxLayout(content)
        c_layout.setSpacing(6)

        shortcuts = [
            ("Space", "Play / Pause playback"),
            ("Left / Right", "Seek backward / forward 10 seconds"),
            ("Shift + Left / Right", "Fine seek 1 second"),
            ("Up / Down", "Increase / decrease volume by 5%"),
            ("M", "Mute / Unmute audio"),
            ("F / F11", "Toggle Fullscreen mode"),
            ("V", "Subtitle track switcher menu"),
            ("A", "Audio track switcher menu"),
            ("Q", "Video clarity / stream quality menu"),
            ("D", "Toggle In-Window Dimensions & Transform Drawer"),
            ("L", "Toggle In-Window Playlist Queue Drawer"),
            ("O", "Open local video file"),
            ("U", "Open YouTube / Stream URL dialog"),
            ("S", "Take instant high-resolution screenshot"),
            ("[ / ]", "Decrease / increase playback speed (0.1x steps)"),
            ("Backspace", "Reset playback speed to 1.0x"),
            ("Z / X", "Adjust subtitle delay by ±100ms"),
            ("J / K", "Adjust audio sync latency by ±100ms"),
            ("Esc", "Close side panel or exit fullscreen"),
        ]

        for key, desc in shortcuts:
            row = QHBoxLayout()
            key_badge = QLabel(key)
            key_badge.setStyleSheet("""
                background-color: rgba(139, 92, 246, 0.25);
                color: #f8fafc;
                font-family: monospace;
                font-weight: 700;
                font-size: 13px;
                padding: 4px 10px;
                border-radius: 6px;
                border: 1px solid rgba(139, 92, 246, 0.5);
                min-width: 140px;
            """)
            row.addWidget(key_badge)

            desc_lbl = QLabel(desc)
            desc_lbl.setStyleSheet("color: #cbd5e1; font-size: 13px;")
            row.addWidget(desc_lbl, 1)
            c_layout.addLayout(row)

        scroll.setWidget(content)
        layout.addWidget(scroll, 1)
        return widget
