
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QScrollArea,
    QFrame
)

from PySide6.QtCore import Qt

import qtawesome as qta

from app.services.venta_service import (
    VentaService
)

from app.ui.ventas.components.venta_card import (
    VentaCard
)

from app.ui.ventas.components.venta_detail import (
    VentaDetail
)


class VentasPage(QWidget):

    def __init__(self):
        super().__init__()

        self.init_ui()

        self.cargar_ventas()

    # =====================================================
    # UI
    # =====================================================

    def init_ui(self):

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        main_layout.setSpacing(24)

        
        self.setStyleSheet("""

            QWidget {

                background-color: #0B1120;

                color: #E2E8F0;

                font-family: 'Segoe UI';

                font-size: 14px;

            }

            QScrollArea {

                border: none;

                background: transparent;

            }

            QLineEdit {

                background-color: #111827;

                border: 1px solid #1E293B;

                border-radius: 16px;

                padding: 14px 18px;

                min-height: 24px;

                color: white;

                font-size: 14px;

            }

            QLineEdit:focus {

                border: 1px solid #3B82F6;

            }

            QPushButton {

                background-color: #2563EB;

                border: none;

                border-radius: 16px;

                padding: 14px 18px;

                font-size: 14px;

                font-weight: 600;

                color: white;

            }

            QPushButton:hover {

                background-color: #3B82F6;

            }

            QPushButton:pressed {

                background-color: #1D4ED8;

            }

        """)



        # =====================================================
        # PANEL IZQUIERDO
        # =====================================================

        left_panel = QWidget()

        left_panel.setMaximumWidth(650)

        left_layout = QVBoxLayout()

        left_layout.setContentsMargins(
            10,
            10,
            10,
            10
        )

        left_layout.setSpacing(20)

        # =====================================================
        # HEADER
        # =====================================================

        titulo = QLabel(
            "Cotizaciones"
        )

        titulo.setStyleSheet("""

            font-size: 38px;

            font-weight: 800;

            color: white;

        """)

        subtitulo = QLabel(
            "Gestiona ventas y cotizaciones"
        )

        subtitulo.setStyleSheet("""

            font-size: 14px;

            color: #94a3b8;

        """)

        # =====================================================
        # BUSCADOR
        # =====================================================

        self.buscar_input = QLineEdit()

        self.buscar_input.setPlaceholderText(
            "Buscar cotización..."
        )

        # =====================================================
        # BOTON NUEVA
        # =====================================================

        btn_nueva = QPushButton(
            "  Nueva cotización"
        )

        btn_nueva.setIcon(

            qta.icon(
                "fa5s.plus",
                color="white"
            )

        )

        btn_nueva.setCursor(
            Qt.PointingHandCursor
        )

        btn_nueva.setMinimumHeight(60)

        btn_nueva.setStyleSheet("""

            QPushButton {

                background-color: #3b82f6;

                border: none;

                border-radius: 18px;

                padding: 16px;

                font-size: 16px;

                font-weight: bold;

            }

            QPushButton:hover {

                background-color: #2563eb;

            }

        """)

        # =====================================================
        # SCROLL
        # =====================================================

        self.scroll = QScrollArea()

        self.scroll.setWidgetResizable(
            True
        )

        self.scroll.setFrameShape(
            QFrame.NoFrame
        )

        self.scroll_widget = QWidget()

        self.cards_layout = QVBoxLayout()

        self.cards_layout.setSpacing(20)

        self.cards_layout.setAlignment(
            Qt.AlignTop
        )

        self.scroll_widget.setLayout(
            self.cards_layout
        )

        self.scroll.setWidget(
            self.scroll_widget
        )

        # =====================================================
        # AGREGAR LEFT
        # =====================================================

        left_layout.addWidget(
            titulo
        )

        left_layout.addWidget(
            subtitulo
        )

        left_layout.addSpacing(10)

        left_layout.addWidget(
            self.buscar_input
        )

        left_layout.addWidget(
            btn_nueva
        )

        left_layout.addSpacing(10)

        left_layout.addWidget(
            self.scroll
        )

        left_panel.setLayout(
            left_layout
        )

        # =====================================================
        # PANEL DERECHO
        # =====================================================

        self.detail = VentaDetail()

        self.detail.setMinimumWidth(850)

        self.detail.setStyleSheet("""

            QWidget {

                background-color: #121826;

                border-radius: 28px;

            }

        """)

        # =====================================================
        # MAIN
        # =====================================================

        main_layout.addWidget(
            left_panel,
            4
        )

        main_layout.addWidget(
            self.detail,
            6
        )

        self.setLayout(
            main_layout
        )

    # =====================================================
    # CARGAR VENTAS
    # =====================================================

    def cargar_ventas(self):

        ventas = VentaService.obtener_ventas()

        # =====================================================
        # LIMPIAR
        # =====================================================

        while self.cards_layout.count():

            item = self.cards_layout.takeAt(0)

            widget = item.widget()

            if widget:

                widget.deleteLater()

        # =====================================================
        # CREAR CARDS
        # =====================================================

        for venta in ventas:

            card = VentaCard(
                venta
            )

            card.btn_ver.clicked.connect(

                lambda _, v=venta:
                self.ver_detalle(v)

            )

            self.cards_layout.addWidget(
                card
            )

        self.cards_layout.addStretch()

    # =====================================================
    # DETALLE
    # =====================================================

    def ver_detalle(self, venta):

        self.detail.show()

        self.detail.mostrar_venta(
            venta
        )
