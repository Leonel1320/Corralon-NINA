from PySide6.QtWidgets import QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPen


class GlassCard(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("glassCard")

        self.setMinimumHeight(120)

        self.setStyleSheet("""

            #glassCard {

                background-color: rgba(25, 30, 45, 0.88);

                border: 1px solid rgba(255, 255, 255, 0.06);

                border-radius: 22px;

            }

        """)

    def paintEvent(self, event):

        super().paintEvent(event)

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        # =========================
        # GLOW AZUL
        # =========================

        pen = QPen(
            QColor(58, 134, 255, 40)
        )

        pen.setWidth(2)

        painter.setPen(pen)

        painter.drawRoundedRect(
            self.rect().adjusted(1, 1, -1, -1),
            22,
            22
        )