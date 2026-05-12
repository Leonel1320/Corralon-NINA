from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from PySide6.QtCore import Qt

from app.services.producto_service import ProductoService

from app.ui.products.nuevo_producto_dialog import (
    NuevoProductoDialog
)


class ProductosPage(QWidget):

    def __init__(self):
        super().__init__()

        self.init_ui()

        self.cargar_productos()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # TITULO
        # =========================

        titulo = QLabel("Productos")
        titulo.setObjectName("titulo")

        # =========================
        # TOP BAR
        # =========================

        top_bar = QHBoxLayout()

        self.buscar_input = QLineEdit()
        self.buscar_input.setPlaceholderText(
            "Buscar producto..."
        )

        self.buscar_input.textChanged.connect(
            self.buscar_producto
        )

        self.btn_nuevo = QPushButton(
            "+ Nuevo Producto"
        )

        self.btn_nuevo.setObjectName(
            "btnNuevo"
        )

        self.btn_nuevo.clicked.connect(
            self.abrir_modal_producto
        )

        top_bar.addWidget(self.buscar_input)
        top_bar.addWidget(self.btn_nuevo)

        # =========================
        # TABLA
        # =========================

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(7)

        self.tabla.setHorizontalHeaderLabels([
            "Código",
            "Producto",
            "Stock",
            "Compra",
            "Venta",
            "Editar",
            "Eliminar"
        ])

        # No editable
        self.tabla.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        # Seleccionar fila
        self.tabla.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.tabla.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        # Ocultar numeración lateral
        self.tabla.verticalHeader().setVisible(
            False
        )

        # Ajustar columnas
        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        # Altura filas
        self.tabla.verticalHeader().setDefaultSectionSize(
            55
        )

        # =========================
        # AGREGAR WIDGETS
        # =========================

        layout.addWidget(titulo)

        layout.addLayout(top_bar)

        layout.addWidget(self.tabla)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        self.setStyleSheet("""

            QWidget {
                color: white;
            }

            #titulo {
                font-size: 32px;
                font-weight: bold;
                margin-bottom: 10px;
            }

            QLineEdit {
                background-color: #1e1e1e;
                border: 1px solid #2d2d2d;
                border-radius: 10px;
                padding: 12px;
                color: white;
                font-size: 14px;
            }

            QLineEdit:focus {
                border: 1px solid #3a86ff;
            }

            #btnNuevo {
                background-color: #3a86ff;
                border: none;
                border-radius: 10px;
                padding: 12px 20px;
                font-weight: bold;
            }

            #btnNuevo:hover {
                background-color: #5390ff;
            }

            QTableWidget {
                background-color: #1a1a1a;
                border: 1px solid #2d2d2d;
                border-radius: 12px;
                gridline-color: #2d2d2d;
                font-size: 14px;
                selection-background-color: #2d2d2d;
            }

            QHeaderView::section {
                background-color: #202020;
                color: white;
                padding: 14px;
                border: none;
                font-weight: bold;
            }

            QTableWidget::item {
                padding: 10px;
                border-bottom: 1px solid #2d2d2d;
            }

            #btnEditar {
                background-color: #2d2d2d;
                border: none;
                border-radius: 6px;
                font-size: 14px;
                max-width: 32px;
                max-height: 32px;
            }

            #btnEditar:hover {
                background-color: #3a86ff;
            }

            #btnEliminar {
                background-color: #2d2d2d;
                border: none;
                border-radius: 6px;
                font-size: 14px;
                max-width: 32px;
                max-height: 32px;
            }

            #btnEliminar:hover {
                background-color: #d62828;
            }

        """)

    def cargar_productos(self):

        productos = ProductoService.obtener_productos()

        self.tabla.setRowCount(0)

        self.tabla.setRowCount(len(productos))

        for fila, producto in enumerate(productos):

            datos = [
                producto["codigo"],
                producto["nombre"],
                producto["stock"],
                producto["compra"],
                producto["venta"]
            ]

            for columna, valor in enumerate(datos):

                item = QTableWidgetItem(valor)

                item.setTextAlignment(
                    Qt.AlignCenter
                )

                self.tabla.setItem(
                    fila,
                    columna,
                    item
                )

            # =========================
            # BOTON EDITAR
            # =========================

            btn_editar = QPushButton("✏")

            btn_editar.setObjectName(
                "btnEditar"
            )

            btn_editar.setFixedSize(32, 32)

            btn_editar.setCursor(
                Qt.PointingHandCursor
            )

            btn_editar.clicked.connect(
                lambda _, p=producto:
                self.editar_producto(p)
            )

            self.tabla.setCellWidget(
                fila,
                5,
                btn_editar
            )

            # =========================
            # BOTON ELIMINAR
            # =========================

            btn_eliminar = QPushButton("🗑")

            btn_eliminar.setObjectName(
                "btnEliminar"
            )

            btn_eliminar.setFixedSize(32, 32)

            btn_eliminar.setCursor(
                Qt.PointingHandCursor
            )

            btn_eliminar.clicked.connect(
                lambda _, c=producto["codigo"]:
                self.eliminar_producto(c)
            )

            self.tabla.setCellWidget(
                fila,
                6,
                btn_eliminar
            )

    def abrir_modal_producto(self):

        dialog = NuevoProductoDialog()

        resultado = dialog.exec()

        if resultado:

            self.cargar_productos()

    def eliminar_producto(self, codigo):

        confirmacion = QMessageBox.question(
            self,
            "Eliminar",
            "¿Desea eliminar este producto?"
        )

        if confirmacion == QMessageBox.Yes:

            ProductoService.eliminar_producto(
                codigo
            )

            self.cargar_productos()

    def editar_producto(self, producto):

        dialog = NuevoProductoDialog(
            producto
        )

        resultado = dialog.exec()

        if resultado:

            self.cargar_productos()

    def buscar_producto(self):

        texto = self.buscar_input.text().lower()

        productos = ProductoService.obtener_productos()

        productos_filtrados = []

        for producto in productos:

            if (
                texto in producto["nombre"].lower()
                or
                texto in producto["codigo"].lower()
            ):

                productos_filtrados.append(
                    producto
                )

        self.tabla.setRowCount(0)

        self.tabla.setRowCount(
            len(productos_filtrados)
        )

        for fila, producto in enumerate(
            productos_filtrados
        ):

            datos = [
                producto["codigo"],
                producto["nombre"],
                producto["stock"],
                producto["compra"],
                producto["venta"]
            ]

            for columna, valor in enumerate(datos):

                item = QTableWidgetItem(valor)

                item.setTextAlignment(
                    Qt.AlignCenter
                )

                self.tabla.setItem(
                    fila,
                    columna,
                    item
                )

            # BOTON EDITAR
            btn_editar = QPushButton("✏")

            btn_editar.setObjectName(
                "btnEditar"
            )

            btn_editar.setFixedSize(32, 32)

            btn_editar.clicked.connect(
                lambda _, p=producto:
                self.editar_producto(p)
            )

            self.tabla.setCellWidget(
                fila,
                5,
                btn_editar
            )

            # BOTON ELIMINAR
            btn_eliminar = QPushButton("🗑")

            btn_eliminar.setObjectName(
                "btnEliminar"
            )

            btn_eliminar.setFixedSize(32, 32)

            btn_eliminar.clicked.connect(
                lambda _, c=producto["codigo"]:
                self.eliminar_producto(c)
            )

            self.tabla.setCellWidget(
                fila,
                6,
                btn_eliminar
            )