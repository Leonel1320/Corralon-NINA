from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout,
    QLabel
)

from PySide6.QtCore import Qt

from app.ui.ventas.components.glass_card import (
    GlassCard
)

from app.ui.ventas.components.status_badge import (
    StatusBadge
)

from app.ui.ventas.components.icon_button import (
    IconButton
)


class VentaCard(GlassCard):

    def __init__(self, venta):

        super().__init__()

        self.venta = venta

        self.init_ui()

    # =====================================================
    # UI
    # =====================================================

    def init_ui(self):

        self.setMinimumHeight(220)

        layout = QVBoxLayout()

        layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        layout.setSpacing(18)

        # =====================================================
        # TOP
        # =====================================================

        top_layout = QHBoxLayout()

        # ID
        id_layout = QVBoxLayout()

        id_label = QLabel(
            self.venta["id"]
        )

        id_label.setStyleSheet("""

            font-size: 28px;

            font-weight: 800;

            color: white;

        """)

        fecha_label = QLabel(
            self.venta["fecha"]
        )

        fecha_label.setStyleSheet("""

            color: #94a3b8;

            font-size: 13px;

        """)

        id_layout.addWidget(
            id_label
        )

        id_layout.addWidget(
            fecha_label
        )

        # BADGE
        badge = StatusBadge(
            self.venta["estado"]
        )

        top_layout.addLayout(
            id_layout
        )

        top_layout.addStretch()

        top_layout.addWidget(
            badge
        )

        # =====================================================
        # CLIENTE
        # =====================================================

        cliente = "Sin cliente"

        if self.venta["cliente"]:

            cliente = (

                f"{self.venta['cliente']['nombre']} "

                f"{self.venta['cliente']['apellido']}"
            )

        cliente_label = QLabel(
            cliente
        )

        cliente_label.setStyleSheet("""

            font-size: 20px;

            font-weight: 600;

            color: #dbe4ee;

        """)

        # =====================================================
        # TOTAL
        # =====================================================

        total_label = QLabel(

            f"${self.venta['total']:,.2f}"

        )

        total_label.setStyleSheet("""

            font-size: 42px;

            font-weight: 800;

            color: #00f5c4;

        """)

        # =====================================================
        # FOOTER
        # =====================================================

        footer_layout = QHBoxLayout()

        productos = len(
            self.venta["productos"]
        )

        productos_label = QLabel(

            f"{productos} productos"

        )

        productos_label.setStyleSheet("""

            color: #94a3b8;

            font-size: 14px;

        """)

        self.btn_ver = IconButton(
            "Ver detalle",
            "fa5s.eye"
        )

        footer_layout.addWidget(
            productos_label
        )

        footer_layout.addStretch()

        footer_layout.addWidget(
            self.btn_ver
        )

        # =====================================================
        # AGREGAR
        # =====================================================

        layout.addLayout(
            top_layout
        )

        layout.addSpacing(10)

        layout.addWidget(
            cliente_label
        )

        layout.addSpacing(10)

        layout.addWidget(
            total_label
        )

        layout.addStretch()

        layout.addLayout(
            footer_layout
        )

        self.setLayout(layout)

