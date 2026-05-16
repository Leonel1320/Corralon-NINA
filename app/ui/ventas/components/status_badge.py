from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt


class StatusBadge(QLabel):

    def __init__(self, estado):
        super().__init__()

        self.estado = estado

        self.init_ui()

    def init_ui(self):

        self.setText(
            self.estado
        )

        self.setAlignment(
            Qt.AlignCenter
        )

        self.setFixedHeight(34)

        self.setMinimumWidth(120)

        color = self.obtener_color()

        self.setStyleSheet(f"""

            QLabel {{

                background-color: {color}22;

                border: 1px solid {color}55;

                color: {color};

                border-radius: 12px;

                padding-left: 14px;
                padding-right: 14px;

                font-size: 13px;

                font-weight: bold;
            }}

        """)

    # =====================================================
    # COLOR
    # =====================================================

    def obtener_color(self):

        if self.estado == "CONFIRMADA":

            return "#00e676"

        elif self.estado == "CANCELADA":

            return "#ff5c7a"

        elif self.estado == "PENDIENTE":

            return "#ffb703"

        return "#3a86ff"