"""
Floating On-Screen Display (OSD) overlay badge with smooth fade animation.
"""

from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt6.QtWidgets import QWidget, QLabel, QHBoxLayout, QGraphicsOpacityEffect


class OSDOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 8)

        self.label = QLabel("", self)
        self.label.setStyleSheet("""
            QLabel {
                background-color: rgba(15, 20, 30, 0.88);
                color: #ffffff;
                font-family: 'Inter', sans-serif;
                font-size: 14px;
                font-weight: 600;
                padding: 10px 22px;
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
        """)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        # Opacity effect for fade animation
        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self.opacity_effect)
        self.opacity_effect.setOpacity(0.0)

        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self._fade_out)

        self.anim = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.anim.setDuration(250)
        self.anim.setEasingCurve(QEasingCurve.Type.InOutQuad)

    def show_message(self, text, duration_ms=2000):
        self.label.setText(text)
        self.adjustSize()
        self._update_position()

        self.anim.stop()
        self.opacity_effect.setOpacity(1.0)
        self.show()

        self.hide_timer.start(duration_ms)

    def _fade_out(self):
        self.anim.stop()
        self.anim.setStartValue(self.opacity_effect.opacity())
        self.anim.setEndValue(0.0)
        self.anim.start()

    def _update_position(self):
        if self.parent():
            parent_rect = self.parent().rect()
            x = (parent_rect.width() - self.width()) // 2
            y = 40  # Top center
            self.move(max(10, x), y)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._update_position()
