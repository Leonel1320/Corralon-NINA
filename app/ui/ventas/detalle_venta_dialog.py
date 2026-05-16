from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView
)

from PySide6.QtCore import Qt


class DetalleVentaDialog(QDialog):

    def __init__(self, venta):
        super().__init__()

        self.venta = venta

        self.setWindowTitle(
            f"Detalle {venta['id']}"
        )

        self.resize(800, 600)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # DATOS
        # =========================

        cliente = QLabel(

            f"Cliente: "

            f"{self.venta['cliente']['nombre']} "

            f"{self.venta['cliente']['apellido']}"
        )

        fecha = QLabel(
            f"Fecha: {self.venta['fecha']}"
        )

        estado = QLabel(
            f"Estado: {self.venta['estado']}"
        )

        total = QLabel(
            f"TOTAL: ${self.venta['total']:,.2f}"
        )

        total.setObjectName("total")

        # =========================
        # TABLA
        # =========================

        tabla = QTableWidget()

        tabla.setColumnCount(5)

        tabla.setHorizontalHeaderLabels([
            "Código",
            "Producto",
            "Cantidad",
            "Precio",
            "Subtotal"
        ])

        tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        tabla.verticalHeader().setVisible(
            False
        )

        productos = self.venta["productos"]

        tabla.setRowCount(
            len(productos)
        )

        for fila, producto in enumerate(
            productos
        ):

            datos = [

                producto["codigo"],

                producto["nombre"],

                str(producto["cantidad"]),

                f"${producto['precio']:,.2f}",

                f"${producto['subtotal']:,.2f}"
            ]

            for columna, valor in enumerate(
                datos
            ):

                item = QTableWidgetItem(
                    valor
                )

                item.setTextAlignment(
                    Qt.AlignCenter
                )

                tabla.setItem(
                    fila,
                    columna,
                    item
                )

        # =========================
        # AGREGAR
        # =========================

        layout.addWidget(cliente)

        layout.addWidget(fecha)

        layout.addWidget(estado)

        layout.addSpacing(20)

        layout.addWidget(tabla)

        layout.addSpacing(20)

        layout.addWidget(total)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        self.setStyleSheet("""

            QDialog {
                background-color: #121212;
                color: white;
                font-size: 14px;
            }

            QLabel {
                font-size: 16px;
            }

            #total {
                font-size: 24px;
                font-weight: bold;
                color: #06d6a0;
            }

            QTableWidget {
                background-color: #1e1e1e;
                border: none;
                border-radius: 10px;
                gridline-color: #2d2d2d;
            }

            QHeaderView::section {
                background-color: #2d2d2d;
                padding: 10px;
                border: none;
                font-weight: bold;
            }

        """)