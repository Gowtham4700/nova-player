"""
Integrated in-window Studio Drawer for Nova Player.
Embeds Subtitle Customization, Dimensions, Equalizer, and Playlist directly into
the main player window with tabs — strictly ZERO separate popup windows.
"""

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTabWidget, QScrollArea, QFrame
)
import qtawesome as qta


class IntegratedStudioDrawer(QFrame):
    close_requested = pyqtSignal()

    def __init__(self, engine, config_manager, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.config = config_manager
        self.setFixedWidth(460)
        self.setObjectName("studioDrawer")

        self._build_ui()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        # Header with Drawer Title & Close Button
        header = QHBoxLayout()
        self.title_icon = QLabel()
        self.title_icon.setPixmap(qta.icon("fa5s.sliders-h", color="#8b5cf6").pixmap(20, 20))
        header.addWidget(self.title_icon)

        self.title_label = QLabel("Studio & Customization")
        self.title_label.setStyleSheet("font-size: 16px; font-weight: 700; color: #f8fafc;")
        header.addWidget(self.title_label)

        header.addStretch()

        close_btn = QPushButton()
        close_btn.setObjectName("iconBtn")
        close_btn.setIcon(qta.icon("fa5s.times", color="#94a3b8"))
        close_btn.setFixedSize(32, 32)
        close_btn.setToolTip("Close Studio Panel (Esc)")
        close_btn.clicked.connect(self.close_requested.emit)
        header.addWidget(close_btn)

        main_layout.addLayout(header)

        # Tab Widget
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget, 1)

    def add_studio_tab(self, widget, label, icon_name="fa5s.cog"):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("background-color: transparent;")
        scroll.setWidget(widget)
        self.tab_widget.addTab(scroll, qta.icon(icon_name, color="#ffffff"), label)

    def switch_to_tab(self, index):
        self.tab_widget.setCurrentIndex(index)
        self.show()
