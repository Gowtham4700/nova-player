"""
Modern slide-out playlist drawer for Nova Player.
"""

from pathlib import Path
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QListWidget, QListWidgetItem, QFileDialog
)
import qtawesome as qta


class PlaylistDrawer(QWidget):
    item_activated = pyqtSignal(str)  # Emits file path
    repeat_mode_changed = pyqtSignal(str)  # 'off', 'all', 'one'
    shuffle_toggled = pyqtSignal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(320)
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(15, 18, 28, 0.95);
                border-left: 1px solid rgba(139, 92, 246, 0.25);
            }
        """)

        self.playlist = []  # list of filepaths
        self.current_index = -1
        self.repeat_mode = "off"  # off, all, one
        self.is_shuffled = False

        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        # Header
        header = QHBoxLayout()
        icon = QLabel()
        icon.setPixmap(qta.icon("fa5s.list-ul", color="#8b5cf6").pixmap(18, 18))
        header.addWidget(icon)

        title = QLabel("Playlist Queue")
        title.setStyleSheet("font-size: 15px; font-weight: 700; color: #f8fafc;")
        header.addWidget(title)
        header.addStretch()

        close_btn = QPushButton()
        close_btn.setObjectName("iconBtn")
        close_btn.setIcon(qta.icon("fa5s.times", color="#94a3b8"))
        close_btn.clicked.connect(self.hide)
        header.addWidget(close_btn)
        layout.addLayout(header)

        # Search / filter
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Filter videos...")
        self.search_box.textChanged.connect(self._filter_list)
        layout.addWidget(self.search_box)

        # Playlist widget
        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.list_widget, 1)

        # Toolbar
        toolbar = QHBoxLayout()
        add_file_btn = QPushButton()
        add_file_btn.setObjectName("iconBtn")
        add_file_btn.setToolTip("Add Files")
        add_file_btn.setIcon(qta.icon("fa5s.file-video", color="#ffffff"))
        add_file_btn.clicked.connect(self._add_files)
        toolbar.addWidget(add_file_btn)

        add_folder_btn = QPushButton()
        add_folder_btn.setObjectName("iconBtn")
        add_folder_btn.setToolTip("Add Folder")
        add_folder_btn.setIcon(qta.icon("fa5s.folder-plus", color="#ffffff"))
        add_folder_btn.clicked.connect(self._add_folder)
        toolbar.addWidget(add_folder_btn)

        toolbar.addStretch()

        self.repeat_btn = QPushButton()
        self.repeat_btn.setObjectName("iconBtn")
        self.repeat_btn.setToolTip("Repeat Mode (Off)")
        self.repeat_btn.setIcon(qta.icon("fa5s.redo-alt", color="#64748b"))
        self.repeat_btn.clicked.connect(self._cycle_repeat)
        toolbar.addWidget(self.repeat_btn)

        self.shuffle_btn = QPushButton()
        self.shuffle_btn.setObjectName("iconBtn")
        self.shuffle_btn.setToolTip("Shuffle Mode")
        self.shuffle_btn.setIcon(qta.icon("fa5s.random", color="#64748b"))
        self.shuffle_btn.clicked.connect(self._toggle_shuffle)
        toolbar.addWidget(self.shuffle_btn)

        clear_btn = QPushButton()
        clear_btn.setObjectName("iconBtn")
        clear_btn.setToolTip("Clear Playlist")
        clear_btn.setIcon(qta.icon("fa5s.trash-alt", color="#ef4444"))
        clear_btn.clicked.connect(self.clear)
        toolbar.addWidget(clear_btn)

        layout.addLayout(toolbar)

    def add_item(self, filepath, auto_play=False):
        if not filepath:
            return
        filepath = str(filepath)
        if filepath not in self.playlist:
            self.playlist.append(filepath)
            filename = Path(filepath).name if not filepath.startswith("http") else filepath
            item = QListWidgetItem(f"{len(self.playlist)}.  {filename}")
            item.setData(Qt.ItemDataRole.UserRole, filepath)
            self.list_widget.addItem(item)
            idx = len(self.playlist) - 1
        else:
            idx = self.playlist.index(filepath)

        if auto_play:
            self.play_index(idx)

    def _add_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Videos to Add",
            "",
            "Video & Audio (*.mp4 *.mkv *.webm *.avi *.mov *.flv *.wmv *.ts *.m2ts *.mp3 *.flac *.m4a);;All Files (*.*)"
        )
        for f in files:
            self.add_item(f)

    def _add_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder with Media")
        if folder:
            p = Path(folder)
            valid_exts = {".mp4", ".mkv", ".webm", ".avi", ".mov", ".flv", ".wmv", ".ts", ".m2ts"}
            for f in sorted(p.iterdir()):
                if f.suffix.lower() in valid_exts:
                    self.add_item(str(f))

    def _on_item_double_clicked(self, item):
        path = item.data(Qt.ItemDataRole.UserRole)
        if path in self.playlist:
            self.current_index = self.playlist.index(path)
            self.item_activated.emit(path)
            self._highlight_current()

    def play_index(self, idx):
        if 0 <= idx < len(self.playlist):
            self.current_index = idx
            path = self.playlist[idx]
            self.item_activated.emit(path)
            self._highlight_current()

    def play_next(self):
        if not self.playlist:
            return
        if self.repeat_mode == "one":
            self.play_index(self.current_index)
            return

        import random
        if self.is_shuffled and len(self.playlist) > 1:
            next_idx = random.randint(0, len(self.playlist) - 1)
        else:
            next_idx = self.current_index + 1
            if next_idx >= len(self.playlist):
                if self.repeat_mode == "all":
                    next_idx = 0
                else:
                    return  # End of playlist

        self.play_index(next_idx)

    def play_previous(self):
        if not self.playlist:
            return
        prev_idx = max(0, self.current_index - 1)
        self.play_index(prev_idx)

    def _highlight_current(self):
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if i == self.current_index:
                item.setIcon(qta.icon("fa5s.play", color="#8b5cf6"))
                self.list_widget.setCurrentRow(i)
            else:
                item.setIcon(qta.icon("fa5s.film", color="#64748b"))

    def _filter_list(self, query):
        query = query.lower()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            item.setHidden(query not in item.text().lower())

    def _cycle_repeat(self):
        if self.repeat_mode == "off":
            self.repeat_mode = "all"
            self.repeat_btn.setIcon(qta.icon("fa5s.redo-alt", color="#8b5cf6"))
            self.repeat_btn.setToolTip("Repeat All")
        elif self.repeat_mode == "all":
            self.repeat_mode = "one"
            self.repeat_btn.setIcon(qta.icon("fa5s.redo", color="#22c55e"))
            self.repeat_btn.setToolTip("Repeat Track")
        else:
            self.repeat_mode = "off"
            self.repeat_btn.setIcon(qta.icon("fa5s.redo-alt", color="#64748b"))
            self.repeat_btn.setToolTip("Repeat Off")
        self.repeat_mode_changed.emit(self.repeat_mode)

    def _toggle_shuffle(self):
        self.is_shuffled = not self.is_shuffled
        color = "#8b5cf6" if self.is_shuffled else "#64748b"
        self.shuffle_btn.setIcon(qta.icon("fa5s.random", color=color))
        self.shuffle_toggled.emit(self.is_shuffled)

    def clear(self):
        self.playlist.clear()
        self.list_widget.clear()
        self.current_index = -1
