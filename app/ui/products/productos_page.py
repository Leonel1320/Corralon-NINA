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