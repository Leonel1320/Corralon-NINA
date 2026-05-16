
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame
)

from PySide6.QtCore import Qt

import qtawesome as qta

from app.ui.ventas.components.icon_button import (
    IconButton
)

from app.ui.ventas.components.status_badge import (
    StatusBadge
)


class VentaDetail(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumWidth(850)

        self.init_empty()

    # =====================================================
    # EMPTY
    # =====================================================

    def init_empty(self):

        layout = QVBoxLayout()

        layout.setAlignment(
            Qt.AlignCenter
        )

        icono = QLabel()

        icono.setPixmap(

            qta.icon(
                "fa5s.file-invoice-dollar",
                color="#3a86ff"
            ).pixmap(120, 120)
        )

        titulo = QLabel(
            "Selecciona una cotización"
        )

        titulo.setStyleSheet("""

            font-size: 32px;

            font-weight: bold;

            color: white;

        """)

        subtitulo = QLabel(
            "Visualiza información detallada"
        )

        subtitulo.setStyleSheet("""

            font-size: 15px;

            color: #94a3b8;

        """)

        layout.addWidget(
            icono,
            alignment=Qt.AlignCenter
        )

        layout.addSpacing(20)

        layout.addWidget(
            titulo,
            alignment=Qt.AlignCenter
        )

        layout.addWidget(
            subtitulo,
            alignment=Qt.AlignCenter
        )

        self.setLayout(layout)

    # =====================================================
    # MOSTRAR DETALLE
    # =====================================================

    def mostrar_venta(self, venta):

        # =====================================================
        # LIMPIAR LAYOUT ANTERIOR
        # =====================================================

        old_layout = self.layout()

        if old_layout:

            while old_layout.count():

                item = old_layout.takeAt(0)

                widget = item.widget()

                if widget:

                    widget.deleteLater()

        # =====================================================
        # NUEVO LAYOUT
        # =====================================================

        layout = QVBoxLayout()

        layout.setContentsMargins(
            40,
            40,
            40,
            40
        )

        layout.setSpacing(24)

        # =====================================================
        # HEADER
        # =====================================================

        top_layout = QHBoxLayout()

        left_info = QVBoxLayout()

        titulo = QLabel(
            venta["id"]
        )

        titulo.setStyleSheet("""

            font-size: 42px;

            font-weight: 800;

            color: white;

        """)

        cliente = "Sin cliente"

        if venta["cliente"]:

            cliente = (

                f"{venta['cliente']['nombre']} "

                f"{venta['cliente']['apellido']}"

            )

        cliente_label = QLabel(
            cliente
        )

        cliente_label.setStyleSheet("""

            font-size: 18px;

            color: #dbe4ee;

        """)

        fecha_label = QLabel(
            venta["fecha"]
        )

        fecha_label.setStyleSheet("""

            color: #94a3b8;

            font-size: 14px;

        """)

        left_info.addWidget(
            titulo
        )

        left_info.addWidget(
            cliente_label
        )

        left_info.addWidget(
            fecha_label
        )

        badge = StatusBadge(
            venta["estado"]
        )

        top_layout.addLayout(
            left_info
        )

        top_layout.addStretch()

        top_layout.addWidget(
            badge
        )

        # =====================================================
        # TOTAL
        # =====================================================

        total_card = QFrame()

        total_card.setStyleSheet("""

            background-color: #111827;
            border: 1px solid #1E293B;      

            border-radius: 24px;

            padding: 20px;

        """)

        total_layout = QVBoxLayout()

        total_title = QLabel(
            "TOTAL"
        )

        total_title.setStyleSheet("""

            color: #94a3b8;

            font-size: 14px;

            font-weight: bold;

        """)

        total_label = QLabel(

            f"${venta['total']:,.2f}"

        )

        total_label.setStyleSheet("""

            font-size: 52px;

            font-weight: 800;

            color: #00f5c4;

        """)

        total_layout.addWidget(
            total_title
        )

        total_layout.addSpacing(10)

        total_layout.addWidget(
            total_label
        )

        total_card.setLayout(
            total_layout
        )

        # =====================================================
        # PRODUCTOS
        # =====================================================

        productos_title = QLabel(
            "Productos"
        )

        productos_title.setStyleSheet("""

            font-size: 24px;

            font-weight: bold;

            color: white;

        """)

        # =====================================================
        # AGREGAR
        # =====================================================

        layout.addLayout(
            top_layout
        )

        layout.addWidget(
            total_card
        )

        layout.addWidget(
            productos_title
        )

        # =====================================================
        # ITEMS
        # =====================================================

        for producto in venta["productos"]:

            item = QFrame()

            item.setStyleSheet("""

                background-color: #111827;
                border: 1px solid #1E293B;
                border-radius: 18px;

                padding: 16px;

            """)

            item_layout = QHBoxLayout()

            nombre = QLabel(
                producto["nombre"]
            )

            nombre.setStyleSheet("""

                font-size: 16px;

                font-weight: bold;

                color: white;

            """)

            cantidad = QLabel(
                f"x{producto['cantidad']}"
            )

            cantidad.setStyleSheet("""

                color: #94a3b8;

                font-size: 14px;

            """)

            subtotal = QLabel(

                f"${producto['subtotal']:,.2f}"

            )

            subtotal.setStyleSheet("""

                font-size: 18px;

                font-weight: bold;

                color: #00f5c4;

            """)

            item_layout.addWidget(
                nombre
            )

            item_layout.addStretch()

            item_layout.addWidget(
                cantidad
            )

            item_layout.addSpacing(20)

            item_layout.addWidget(
                subtotal
            )

            item.setLayout(
                item_layout
            )

            layout.addWidget(
                item
            )

        layout.addStretch()

        # =====================================================
        # BOTONES
        # =====================================================

        botones_layout = QHBoxLayout()

        btn_confirmar = IconButton(
            "Confirmar",
            "fa5s.check",
            "#00b894"
        )

        btn_editar = IconButton(
            "Editar",
            "fa5s.edit",
            "#ffb703"
        )

        btn_cancelar = IconButton(
            "Cancelar",
            "fa5s.times",
            "#ef476f"
        )

        botones_layout.addWidget(
            btn_confirmar
        )

        botones_layout.addWidget(
            btn_editar
        )

        botones_layout.addWidget(
            btn_cancelar
        )

        layout.addLayout(
            botones_layout
        )

        # =====================================================
        # REEMPLAZAR LAYOUT
        # =====================================================

        QWidget().setLayout(
            self.layout()
        )

        self.setLayout(
            layout
        )

