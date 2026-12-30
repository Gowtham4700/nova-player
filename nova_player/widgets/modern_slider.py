"""
Modern interactive slider with instant click-to-seek and hover timestamp preview.
"""

from PyQt6.QtCore import Qt, pyqtSignal, QPoint
from PyQt6.QtWidgets import QSlider, QToolTip


class ModernSlider(QSlider):
    clicked = pyqtSignal(float)  # Emits normalized position 0.0 to 1.0
    hovered = pyqtSignal(float)

    def __init__(self, orientation=Qt.Orientation.Horizontal, parent=None):
        super().__init__(orientation, parent)
        self.setMouseTracking(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._duration = 0.0
        self._is_dragging = False

    def set_duration(self, dur):
        self._duration = max(0.0, float(dur))

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_dragging = True
            val = self._pixel_to_value(event.position().x())
            self.setValue(val)
            norm = val / max(1, self.maximum())
            self.clicked.emit(norm)
            event.accept()
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        val = self._pixel_to_value(event.position().x())
        norm = val / max(1, self.maximum())
        self.hovered.emit(norm)

        # Show hover tooltip timestamp if duration is known
        if self._duration > 0:
            target_sec = norm * self._duration
            time_str = self._format_time(target_sec)
            pos = self.mapToGlobal(QPoint(int(event.position().x()), -28))
            QToolTip.showText(pos, time_str, self)

        if self._is_dragging:
            self.setValue(val)
            self.clicked.emit(norm)
            event.accept()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_dragging = False
            event.accept()
        else:
            super().mouseReleaseEvent(event)

    def wheelEvent(self, event):
        # Strictly ignore mouse wheel scrolling to prevent accidental value jumps.
        # Requires user to hold and move.
        event.ignore()

    def _pixel_to_value(self, px):
        width = self.width()
        if width <= 0:
            return 0
        ratio = max(0.0, min(1.0, px / width))
        return int(ratio * self.maximum())

    @staticmethod
    def _format_time(seconds):
        seconds = int(seconds or 0)
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        if h > 0:
            return f"{h:02d}:{m:02d}:{s:02d}"
        return f"{m:02d}:{s:02d}"
