"""
Main Application Window for Nova Player.
Combines video viewport, prominent comfortable controls, and integrated
in-window side drawer for dimensions and playlist.
STRICTLY ONE SINGLE UNIFIED WINDOW — NO POPUP WINDOWS.
"""

from pathlib import Path
from PyQt6.QtCore import Qt, QTimer, QPoint, QEvent
from PyQt6.QtGui import QKeySequence, QShortcut
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFileDialog, QMenu
)
import qtawesome as qta

from .config import ConfigManager
from .theme import THEMES, get_stylesheet
from .engine import PlayerEngine
from .utils import pick_file_native
from .widgets import (
    VideoWidget, ControlsBar, OSDOverlay,
    DimensionStudioDialog, PlaylistDrawer,
    OpenUrlDialog, IntegratedStudioDrawer, SettingsDialog
)


class NovaWindow(QMainWindow):
    def __init__(self, initial_file=None):
        super().__init__()
        self.setWindowTitle("Nova Player")
        self.resize(1180, 740)
        self.setMinimumSize(780, 520)

        self.config = ConfigManager()
        self.current_theme = self.config.get("theme_name", "super_modern")
        self.setStyleSheet(get_stylesheet(self.current_theme))

        # Auto-hide timer for controls and cursor in playback (10 seconds)
        self.auto_hide_timer = QTimer(self)
        self.auto_hide_timer.setInterval(10000)
        self.auto_hide_timer.timeout.connect(self._auto_hide_controls)
        self.controls_hidden = False

        self._build_ui()
        self._init_engine()
        self._connect_signals()
        self._setup_shortcuts()

        # Mouse tracking & event filter to guarantee responsive controls/cursor wakeup
        self.setMouseTracking(True)
        self.installEventFilter(self)
        self.controls_bar.installEventFilter(self)
        self.top_bar.installEventFilter(self)
        self.video_widget.installEventFilter(self)

        # If a file was passed via CLI or drag, play it
        if initial_file:
            self.playlist_widget.add_item(initial_file, auto_play=True)

    def _build_ui(self):
        # Central widget
        self.central_widget = QWidget(self)
        self.central_widget.setObjectName("centralWidget")
        self.setCentralWidget(self.central_widget)

        main_vbox = QVBoxLayout(self.central_widget)
        main_vbox.setContentsMargins(0, 0, 0, 0)
        main_vbox.setSpacing(0)

        # 1. Top Minimal Bar (Title, Open File, Open URL, Settings)
        self.top_bar = QWidget()
        self.top_bar.setObjectName("topBarFrame")
        self.top_bar.setFixedHeight(48)
        tb_layout = QHBoxLayout(self.top_bar)
        tb_layout.setContentsMargins(20, 0, 20, 0)

        # App Brand & Logo
        brand_icon = QLabel()
        brand_icon.setPixmap(qta.icon("fa5s.play-circle", color="#8b5cf6").pixmap(24, 24))
        tb_layout.addWidget(brand_icon)

        self.title_label = QLabel("Nova Player")
        self.title_label.setObjectName("mediaTitle")
        self.title_label.setStyleSheet("font-size: 15px; font-weight: 700;")
        tb_layout.addWidget(self.title_label)

        tb_layout.addStretch()

        # Quick Open Buttons
        open_file_btn = QPushButton(" Open File")
        open_file_btn.setIcon(qta.icon("fa5s.folder-open", color="#ffffff"))
        open_file_btn.clicked.connect(self._open_file_dialog)
        tb_layout.addWidget(open_file_btn)

        open_url_btn = QPushButton(" Open URL")
        open_url_btn.setIcon(qta.icon("fa5s.globe", color="#ffffff"))
        open_url_btn.clicked.connect(self._open_url_dialog)
        tb_layout.addWidget(open_url_btn)

        # Settings Button
        settings_btn = QPushButton(" Settings")
        settings_btn.setIcon(qta.icon("fa5s.cog", color="#ffffff"))
        settings_btn.clicked.connect(lambda: self._open_settings_dialog(0))
        tb_layout.addWidget(settings_btn)

        main_vbox.addWidget(self.top_bar)

        # 2. Middle Area (Video Viewport on Left + Integrated Drawer on Right)
        self.middle_widget = QWidget()
        mid_layout = QHBoxLayout(self.middle_widget)
        mid_layout.setContentsMargins(0, 0, 0, 0)
        mid_layout.setSpacing(0)

        # Video Viewport Container
        self.video_container = QWidget()
        vc_layout = QVBoxLayout(self.video_container)
        vc_layout.setContentsMargins(0, 0, 0, 0)
        vc_layout.setSpacing(0)

        self.video_widget = VideoWidget(self.video_container)
        self.video_widget.open_file_requested.connect(self._open_file_dialog)
        self.video_widget.open_url_requested.connect(self._open_url_dialog)
        vc_layout.addWidget(self.video_widget)

        # Floating OSD overlay placed over the video container
        self.osd = OSDOverlay(self.video_container)

        mid_layout.addWidget(self.video_container, 1)
        main_vbox.addWidget(self.middle_widget, 1)

        # 3. Bottom Prominent Controls Bar (Tall, comfortable, prominent!)
        self.controls_bar = ControlsBar(self.central_widget)
        main_vbox.addWidget(self.controls_bar)

    def _init_engine(self):
        wid = self.video_widget.get_wid()
        self.engine = PlayerEngine(self.config, wid=wid)

        # In-Window Studio Drawer: ONLY Dimensions and Playlist (as requested)
        self.studio_drawer = IntegratedStudioDrawer(self.engine, self.config, self.middle_widget)
        self.studio_drawer.close_requested.connect(self.studio_drawer.hide)

        # Tab 0: Dimensions Studio Tab
        self.dim_studio = DimensionStudioDialog(self.engine, self.config, self.studio_drawer)
        self.studio_drawer.add_studio_tab(self.dim_studio, "Dimensions", "fa5s.expand-arrows-alt")

        # Tab 1: Playlist Queue Tab
        self.playlist_widget = PlaylistDrawer(self.studio_drawer)
        self.studio_drawer.add_studio_tab(self.playlist_widget, "Playlist", "fa5s.list-ul")

        # Initially hidden
        self.studio_drawer.hide()
        self.middle_widget.layout().addWidget(self.studio_drawer)

    def _connect_signals(self):
        # Engine -> UI
        self.engine.time_changed.connect(self.controls_bar.set_time)
        self.engine.duration_changed.connect(self._on_duration_changed)
        self.engine.state_changed.connect(self._on_state_changed)
        self.engine.file_loaded.connect(self._on_file_loaded)
        self.engine.file_ended.connect(self._on_file_ended)
        self.engine.volume_changed.connect(self.controls_bar.set_volume_display)
        self.engine.speed_changed.connect(self.controls_bar.set_speed_display)
        self.engine.quality_changed.connect(lambda q: self.controls_bar.set_quality_display(self.engine.get_quality_short_label()))
        self.engine.osd_requested.connect(self.show_osd)

        # Video Widget Gestures -> Actions
        self.video_widget.single_clicked.connect(self.engine.toggle_play)
        self.video_widget.double_clicked.connect(self.toggle_fullscreen)
        self.video_widget.wheel_scrolled.connect(self._on_mouse_wheel)
        self.video_widget.file_dropped.connect(self._on_file_dropped)
        self.video_widget.subtitle_dropped.connect(self._on_subtitle_dropped)
        self.video_widget.mouse_moved.connect(self._on_user_interaction)

        # Controls Bar -> Engine / Actions
        self.controls_bar.play_pause_clicked.connect(self.engine.toggle_play)
        self.controls_bar.previous_clicked.connect(self.playlist_widget.play_previous)
        self.controls_bar.next_clicked.connect(self.playlist_widget.play_next)
        self.controls_bar.seek_relative.connect(lambda sec: self.engine.seek(sec, relative=True))
        self.controls_bar.seek_normalized.connect(self._on_seek_normalized)
        self.controls_bar.volume_changed.connect(self.engine.set_volume)
        self.controls_bar.speed_changed.connect(self.engine.set_speed)

        # Track Selectors & Studio Drawers
        self.controls_bar.subtitles_clicked.connect(self._show_subtitle_track_menu)
        self.controls_bar.audio_clicked.connect(self._show_audio_track_menu)
        self.controls_bar.quality_clicked.connect(self._show_quality_menu)
        self.controls_bar.dimensions_clicked.connect(lambda: self._toggle_drawer_tab(0))
        self.controls_bar.playlist_clicked.connect(lambda: self._toggle_drawer_tab(1))

        self.controls_bar.fullscreen_clicked.connect(self.toggle_fullscreen)

        # Initialize quality display
        self.controls_bar.set_quality_display(self.engine.get_quality_short_label())

        # Playlist Drawer -> Actions
        self.playlist_widget.item_activated.connect(self.engine.play_file)

    def _setup_shortcuts(self):
        shortcuts = [
            ("Space", self.engine.toggle_play),
            ("Left", lambda: self.engine.seek(-5, relative=True)),
            ("Right", lambda: self.engine.seek(5, relative=True)),
            ("Shift+Left", lambda: self.engine.seek(-1, relative=True)),
            ("Shift+Right", lambda: self.engine.seek(1, relative=True)),
            ("Ctrl+Left", lambda: self.engine.seek(-30, relative=True)),
            ("Ctrl+Right", lambda: self.engine.seek(30, relative=True)),
            ("Ctrl+,", lambda: self._open_settings_dialog(0)),
            ("Up", lambda: self.engine.set_volume(self.controls_bar.vol_slider.value() + 5)),
            ("Down", lambda: self.engine.set_volume(self.controls_bar.vol_slider.value() - 5)),
            ("M", self.controls_bar._toggle_mute),
            ("F", self.toggle_fullscreen),
            ("F11", self.toggle_fullscreen),
            ("S", self.engine.take_screenshot),
            ("V", self._show_subtitle_track_menu),
            ("A", self._show_audio_track_menu),
            ("Q", self._show_quality_menu),
            ("D", lambda: self._toggle_drawer_tab(0)),
            ("L", lambda: self._toggle_drawer_tab(1)),
            ("O", self._open_file_dialog),
            ("U", self._open_url_dialog),
            ("[", lambda: self.engine.set_speed(max(0.25, round(self.engine.mpv.speed - 0.1, 2)))),
            ("]", lambda: self.engine.set_speed(min(4.0, round(self.engine.mpv.speed + 0.1, 2)))),
            ("Backspace", lambda: self.engine.set_speed(1.0)),
            ("Z", lambda: self.engine.adjust_subtitle_delay(-0.1)),
            ("X", lambda: self.engine.adjust_subtitle_delay(0.1)),
            ("J", lambda: self.engine.adjust_audio_delay(-0.1)),
            ("K", lambda: self.engine.adjust_audio_delay(0.1)),
            (".", self.engine.frame_step),
            (",", self.engine.frame_back_step),
            ("R", self.engine.toggle_ab_loop),
            ("Escape", self._on_escape),
        ]

        for key, callback in shortcuts:
            sc = QShortcut(QKeySequence(key), self)
            sc.activated.connect(callback)

    def _toggle_drawer_tab(self, tab_index):
        if self.studio_drawer.isVisible() and self.studio_drawer.tab_widget.currentIndex() == tab_index:
            self.studio_drawer.hide()
        else:
            self.studio_drawer.switch_to_tab(tab_index)

    def _show_subtitle_track_menu(self):
        menu = QMenu(self)

        tracks = self.engine.get_subtitle_tracks()
        has_selected = any(t.get("selected") for t in tracks)

        off_action = menu.addAction("Disable Subtitles (Off)")
        off_action.setCheckable(True)
        off_action.setChecked(not has_selected)
        off_action.triggered.connect(lambda: (self.engine.select_subtitle_track("no"), self.show_osd("Subtitles Disabled")))

        if tracks:
            menu.addSeparator()
            for t in tracks:
                track_id = t["id"]
                title = t["title"]
                lang = t.get("lang", "")
                label = f"{title}" if lang in title else f"{title} [{lang}]"
                act = menu.addAction(label)
                act.setCheckable(True)
                act.setChecked(bool(t.get("selected", False)))
                act.triggered.connect(lambda _, tid=track_id, lbl=label: (self.engine.select_subtitle_track(tid), self.show_osd(f"Subtitle: {lbl}")))

        menu.addSeparator()
        load_act = menu.addAction(qta.icon("fa5s.folder-open", color="#ffffff"), "Load External Subtitle File (.srt, .ass, .vtt)...")
        load_act.triggered.connect(self._load_external_subtitle_dialog)

        settings_act = menu.addAction(qta.icon("fa5s.cog", color="#ffffff"), "Subtitle Styling & Settings...")
        settings_act.triggered.connect(lambda: self._open_settings_dialog(initial_tab=1))

        btn = self.controls_bar.sub_btn
        pos = btn.mapToGlobal(QPoint(0, -menu.sizeHint().height()))
        menu.exec(pos)

    def _show_audio_track_menu(self):
        menu = QMenu(self)

        tracks = self.engine.get_audio_tracks()

        if not tracks:
            empty_act = menu.addAction("No Audio Tracks Detected")
            empty_act.setEnabled(False)
        else:
            for t in tracks:
                track_id = t["id"]
                title = t["title"]
                channels = t.get("channels", 2)
                ch_label = f"{channels}ch"
                label = f"{title} ({ch_label})"
                act = menu.addAction(label)
                act.setCheckable(True)
                act.setChecked(bool(t.get("selected", False)))
                act.triggered.connect(lambda _, tid=track_id, lbl=label: (self.engine.select_audio_track(tid), self.show_osd(f"Audio: {lbl}")))

        menu.addSeparator()
        settings_act = menu.addAction(qta.icon("fa5s.cog", color="#ffffff"), "Audio Delay & Equalizer Settings...")
        settings_act.triggered.connect(lambda: self._open_settings_dialog(initial_tab=2))

        btn = self.controls_bar.audio_btn
        pos = btn.mapToGlobal(QPoint(0, -menu.sizeHint().height()))
        menu.exec(pos)

    def _show_quality_menu(self):
        menu = QMenu(self)
        curr_q = self.engine.get_quality()

        qualities = [
            ("auto", "Auto (Best Available)"),
            ("2160", "4K (2160p Ultra HD)"),
            ("1440", "2K (1440p Quad HD)"),
            ("1080", "1080p (Full HD)"),
            ("720", "720p (HD)"),
            ("480", "480p (Standard Definition)"),
            ("360", "360p (Medium Definition)"),
            ("240", "240p (Low Definition)"),
            ("144", "144p (Data Saver)"),
        ]

        header_act = menu.addAction(qta.icon("fa5s.film", color="#ffffff"), "Video Stream Clarity")
        header_act.setEnabled(False)
        menu.addSeparator()

        for q_key, label in qualities:
            act = menu.addAction(label)
            act.setCheckable(True)
            act.setChecked(curr_q == q_key)
            act.triggered.connect(lambda checked=False, k=q_key: self.engine.set_quality(k))

        menu.addSeparator()
        settings_act = menu.addAction(qta.icon("fa5s.cog", color="#ffffff"), "Default Quality in Settings...")
        settings_act.triggered.connect(lambda: self._open_settings_dialog(initial_tab=3))

        btn = self.controls_bar.quality_btn
        pos = btn.mapToGlobal(QPoint(0, -menu.sizeHint().height()))
        menu.exec(pos)

    def _load_external_subtitle_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Subtitle File",
            "",
            "Subtitles (*.srt *.ass *.ssa *.vtt *.sub);;All Files (*.*)"
        )
        if file_path:
            success = self.engine.add_external_subtitle(file_path)
            if success:
                self.show_osd(f"Loaded Subtitle: {Path(file_path).name}")

    def _on_escape(self):
        if self.isFullScreen():
            self.toggle_fullscreen()
        elif self.studio_drawer.isVisible():
            self.studio_drawer.hide()

    def show_osd(self, message):
        self.osd.show_message(message)

    def _on_duration_changed(self, dur):
        self.controls_bar.set_duration(dur)

    def _on_state_changed(self, is_playing, is_paused):
        self.controls_bar.set_play_state(is_playing)
        if is_playing:
            self.auto_hide_timer.start()
        else:
            self.auto_hide_timer.stop()
            self._show_controls()

    def _on_file_loaded(self, title, duration):
        self.title_label.setText(title)
        self.video_widget.show_video()
        self.show_osd(f"Playing: {title}")
        self._on_user_interaction()

    def _on_file_ended(self):
        self.playlist_widget.play_next()

    def _on_seek_normalized(self, norm):
        dur = self.controls_bar.duration
        if dur > 0:
            target_sec = norm * dur
            self.engine.seek(target_sec, relative=False)

    def _on_mouse_wheel(self, delta_step):
        curr_vol = self.controls_bar.vol_slider.value()
        new_vol = max(0, min(200, curr_vol + delta_step * 5))
        self.engine.set_volume(new_vol)
        self.show_osd(f"Volume: {new_vol}%")

    def _on_file_dropped(self, filepath):
        self.playlist_widget.add_item(filepath, auto_play=True)

    def _on_subtitle_dropped(self, subpath):
        success = self.engine.add_external_subtitle(subpath)
        if success:
            self.show_osd(f"Loaded Subtitle: {Path(subpath).name}")

    def _load_external_subtitle_dialog(self):
        file_path = pick_file_native(
            self,
            title="Select Subtitle File",
            file_filter="Subtitles (*.srt, *.ass, *.vtt, *.sub) | *.srt *.ass *.ssa *.vtt *.sub",
            qt_filter="Subtitles (*.srt *.ass *.ssa *.vtt *.sub);;All Files (*.*)"
        )
        if file_path:
            success = self.engine.add_external_subtitle(file_path)
            if success:
                self.show_osd(f"Loaded Subtitle: {Path(file_path).name}")

    def _open_file_dialog(self):
        file_path = pick_file_native(
            self,
            title="Open Video or Media File",
            file_filter="All Media (*.mp4, *.mkv, *.webm, *.avi, *.mov, *.flv, *.wmv, *.ts) | *.mp4 *.mkv *.webm *.avi *.mov *.flv *.wmv *.ts *.m2ts *.vob *.iso *.mp3 *.flac *.m4a *.wav",
            qt_filter="All Media (*.mp4 *.mkv *.webm *.avi *.mov *.flv *.wmv *.ts *.m2ts *.vob *.iso *.mp3 *.flac *.m4a *.wav);;All Files (*.*)"
        )
        if file_path:
            self.playlist_widget.add_item(file_path, auto_play=True)

    def _open_url_dialog(self):
        dlg = OpenUrlDialog(self)
        dlg.url_submitted.connect(lambda url: self.playlist_widget.add_item(url, auto_play=True))
        dlg.exec()

    def _open_settings_dialog(self, initial_tab=0):
        dlg = SettingsDialog(self.config, self.engine, self, initial_tab=initial_tab)
        dlg.theme_changed.connect(self._apply_theme)
        dlg.exec()

    def toggle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
            self._show_controls()
            self.show_osd("Window Mode")
        else:
            self.showFullScreen()
            self.show_osd("Fullscreen (Press Esc to exit)")
            if self.controls_bar.is_playing:
                self.auto_hide_timer.start(10000)

    def _on_user_interaction(self):
        # User gave movement: bring back controls along with cursor
        if self.controls_hidden:
            self._show_controls()
        if self.controls_bar.is_playing:
            self.auto_hide_timer.start(10000)

    def _auto_hide_controls(self):
        # Vanish controls and cursor 10 seconds after video starts playing / no movement
        if self.controls_bar.is_playing and not self.studio_drawer.isVisible():
            if not self.controls_hidden:
                self.controls_bar.hide()
                self.top_bar.hide()
                self.setCursor(Qt.CursorShape.BlankCursor)
                self.controls_hidden = True

    def _show_controls(self):
        # Restore controls along with the cursor
        if self.controls_hidden:
            self.controls_bar.show()
            self.top_bar.show()
            self.unsetCursor()
            self.controls_hidden = False

    def _apply_theme(self, theme_key):
        self.current_theme = theme_key
        sheet = get_stylesheet(theme_key)
        from PyQt6.QtWidgets import QApplication
        q_app = QApplication.instance()
        if q_app:
            q_app.setStyleSheet(sheet)
        self.setStyleSheet(sheet)
        theme_name = THEMES.get(theme_key, {}).get("name", theme_key.replace('_', ' ').title())
        self.show_osd(f"Theme: {theme_name}")

    def mouseMoveEvent(self, event):
        self._on_user_interaction()
        super().mouseMoveEvent(event)

    def eventFilter(self, obj, event):
        if event.type() in (QEvent.Type.MouseMove, QEvent.Type.MouseButtonPress, QEvent.Type.Wheel):
            self._on_user_interaction()
        return super().eventFilter(obj, event)

    def closeEvent(self, event):
        try:
            self.auto_hide_timer.stop()
            self.engine.terminate()
        except Exception:
            pass
        event.accept()
