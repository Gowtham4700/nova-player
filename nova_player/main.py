"""
Nova Player Entry Point.
"""

import sys
import os
import locale
import argparse
from pathlib import Path

# Force XCB / XWayland backend BEFORE creating QApplication so Qt produces valid X11 window IDs
os.environ["QT_QPA_PLATFORM"] = "xcb"

# Suppress harmless async X11 BadWindow errors during embedded window unmapping
try:
    import ctypes
    x11 = ctypes.cdll.LoadLibrary("libX11.so.6")
    XERRORHANDLE_TYPE = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
    def _x11_error_handler(display, event):
        return 0
    _c_handler = XERRORHANDLE_TYPE(_x11_error_handler)
    x11.XSetErrorHandler(_c_handler)
except Exception:
    pass

from PyQt6.QtCore import QObject, QEvent
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QApplication, QSlider, QComboBox, QAbstractSpinBox, QScrollArea
)
import qtawesome as qta
from .config import ConfigManager
from .theme import get_stylesheet


class HoldAndMoveWheelFilter(QObject):
    """
    Prevents unintended slider and combobox value changes from mouse wheel scrolling.
    Requires click-and-drag ("hold and move") to change slider bars.
    When mouse wheel is used over a slider inside a scrollable panel,
    the event is smoothly forwarded to the scroll area instead.
    """
    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.Wheel:
            if isinstance(obj, (QSlider, QComboBox, QAbstractSpinBox)):
                parent = obj.parent()
                while parent is not None:
                    if isinstance(parent, QScrollArea):
                        QApplication.sendEvent(parent.viewport(), event)
                        return True
                    parent = parent.parent()
                # If not inside a scroll area, consume wheel event so value never jumps accidentally
                return True
        return super().eventFilter(obj, event)


def main():
    parser = argparse.ArgumentParser(description="Nova Player — Super Modern Universal Video Player")
    parser.add_argument("file", nargs="?", help="Video file or network URL to play immediately")
    args = parser.parse_args()

    app = QApplication(sys.argv)
    # Qt resets the C locale during initialization; mpv strictly requires LC_NUMERIC to be 'C'
    locale.setlocale(locale.LC_NUMERIC, 'C')

    app.setApplicationName("Nova Player")
    app.setOrganizationName("NovaPlayer")
    icon_path = Path.home() / ".local/share/icons/hicolor/256x256/apps/nova-player.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))
    else:
        app.setWindowIcon(qta.icon("fa5s.play-circle", color="#8b5cf6"))

    # Install the Hold & Move wheel protector application-wide
    wheel_filter = HoldAndMoveWheelFilter(app)
    app.installEventFilter(wheel_filter)

    # Apply saved theme globally to QApplication
    config = ConfigManager()
    saved_theme = config.get("theme_name", "super_modern")
    app.setStyleSheet(get_stylesheet(saved_theme))

    from .window import NovaWindow

    initial_target = None
    if args.file:
        p = Path(args.file)
        if p.exists():
            initial_target = str(p.resolve())
        elif args.file.startswith(("http://", "https://", "rtsp://", "rtmp://")):
            initial_target = args.file

    window = NovaWindow(initial_file=initial_target)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
