from PySide6.QtWidgets import QPushButton
from PySide6.QtCore import QSize

import qtawesome as qta


class IconButton(QPushButton):

    def __init__(
        self,
        texto,
        icono,
        color="#3a86ff"
    ):

        super().__init__()

        self.texto = texto

        self.icono = icono

        self.color = color

        self.init_ui()

    # =====================================================
    # UI
    # =====================================================

    def init_ui(self):

        self.setText(
            f"  {self.texto}"
        )

        self.setIcon(

            qta.icon(
                self.icono,
                color="white"
            )
        )

        self.setIconSize(
            QSize(18, 18)
        )

        self.setMinimumHeight(54)

        self.setCursor(
            self.cursor()
        )

        self.setStyleSheet(f"""

            QPushButton {{

                background-color: {self.color};

                border: none;

                border-radius: 16px;

                padding-left: 20px;
                padding-right: 20px;

                font-size: 14px;

                font-weight: bold;

                color: white;
            }}

            QPushButton:hover {{

                background-color: #5390ff;
            }}

            QPushButton:pressed {{

                padding-top: 2px;
            }}

        """)