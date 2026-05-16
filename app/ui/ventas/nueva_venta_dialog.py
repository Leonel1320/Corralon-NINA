from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QHeaderView
)
from PySide6.QtWidgets import QCompleter

from PySide6.QtCore import Qt

from app.services.cliente_service import (
    ClienteService
)

from app.services.producto_service import (
    ProductoService
)

from app.services.venta_service import (
    VentaService
)


class NuevaVentaDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.carrito = []

        self.setWindowTitle(
            "Nueva Cotización"
        )

        self.resize(900, 700)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # TITULO
        # =========================

        titulo = QLabel(
            "Nueva Cotización"
        )

        titulo.setObjectName("titulo")

        # =========================
        # CLIENTE
        # =========================

        cliente_layout = QHBoxLayout()

        cliente_label = QLabel(
            "Cliente:"
        )

        self.combo_clientes = QComboBox()

        self.cargar_clientes()

        cliente_layout.addWidget(
            cliente_label
        )

        cliente_layout.addWidget(
            self.combo_clientes
        )

        # =========================
        # PRODUCTOS
        # =========================

        producto_layout = QHBoxLayout()

        self.combo_productos = QComboBox()
        self.combo_productos.setEditable(True)

        self.cargar_productos()

        self.spin_cantidad = QSpinBox()

        self.spin_cantidad.setMinimum(1)

        btn_agregar = QPushButton(
            "➕ Agregar"
        )

        btn_agregar.clicked.connect(
            self.agregar_producto
        )

        producto_layout.addWidget(
            self.combo_productos
        )

        producto_layout.addWidget(
            self.spin_cantidad
        )

        producto_layout.addWidget(
            btn_agregar
        )

        # =========================
        # TABLA CARRITO
        # =========================

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(6)

        self.tabla.setHorizontalHeaderLabels([
            "Código",
            "Producto",
            "Cantidad",
            "Precio",
            "Subtotal",
            "Acciones"
        ])

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabla.verticalHeader().setVisible(
            False
        )

        self.tabla.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        # =========================
        # TOTAL
        # =========================

        self.label_total = QLabel(
            "TOTAL: $0"
        )

        self.label_total.setObjectName(
            "total"
        )

        # =========================
        # BOTON GUARDAR
        # =========================

        btn_guardar = QPushButton(
            "Guardar Cotización"
        )

        btn_guardar.clicked.connect(
            self.guardar_venta
        )

        # =========================
        # AGREGAR
        # =========================

        layout.addWidget(titulo)

        layout.addLayout(cliente_layout)

        layout.addLayout(producto_layout)

        layout.addWidget(self.tabla)

        layout.addWidget(self.label_total)

        layout.addSpacing(20)

        layout.addWidget(btn_guardar)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        self.setStyleSheet("""

            QDialog {
                background-color: #121212;
                color: white;
            }

            #titulo {
                font-size: 28px;
                font-weight: bold;
            }

            #total {
                font-size: 22px;
                font-weight: bold;
                color: #06d6a0;
            }

            QComboBox,
            QSpinBox,
            QTableWidget {
                background-color: #1e1e1e;
                border: 1px solid #2d2d2d;
                border-radius: 10px;
                padding: 10px;
                color: white;
            }

            QHeaderView::section {
                background-color: #2d2d2d;
                padding: 10px;
                border: none;
            }

            QPushButton {
                background-color: #3a86ff;
                border: none;
                border-radius: 10px;
                padding: 12px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #5390ff;
            }

        """)

    def cargar_clientes(self):

        clientes = (
            ClienteService.obtener_clientes()
        )

        self.clientes = clientes

        for cliente in clientes:

            nombre = (
                f"{cliente['nombre']} "
                f"{cliente['apellido']}"
            )

            self.combo_clientes.addItem(
                nombre
            )

    def cargar_productos(self):

        productos = (
            ProductoService.obtener_productos()
        )

        self.productos = productos

        nombres = []

        self.combo_productos.clear()

        for producto in productos:

            texto = (

                f"{producto['nombre']} "

                f"- Stock: {producto['stock']} "

                f"- ${producto['venta']}"
            )

            nombres.append(texto)

            self.combo_productos.addItem(
                texto
            )

        # =========================
        # AUTOCOMPLETE
        # =========================

        completer = QCompleter(nombres)

        completer.setCaseSensitivity(
            Qt.CaseInsensitive
        )

        self.combo_productos.setCompleter(
            completer
        )

    def agregar_producto(self):

        index = (
            self.combo_productos.currentIndex()
        )

        producto = self.productos[index]

        cantidad = (
            self.spin_cantidad.value()
        )

        stock_actual = int(
            producto["stock"]
        )

        # =========================
        # VALIDAR STOCK
        # =========================

        cantidad_carrito = 0

        for item in self.carrito:

            if item["codigo"] == producto["codigo"]:

                cantidad_carrito = item["cantidad"]

        cantidad_total = (
            cantidad_carrito + cantidad
        )

        if cantidad_total > stock_actual:

            QMessageBox.warning(

                self,

                "Stock insuficiente",

                (
                    f"Stock disponible: "
                    f"{stock_actual}"
                )
            )

            return

        precio = float(
            producto["venta"]
            .replace(",", "")
        )

        # =========================
        # SI YA EXISTE EN CARRITO
        # =========================

        for item in self.carrito:

            if item["codigo"] == producto["codigo"]:

                item["cantidad"] += cantidad

                item["subtotal"] = (
                    item["cantidad"]
                    *
                    item["precio"]
                )

                self.actualizar_tabla()

                return

        # =========================
        # NUEVO PRODUCTO
        # =========================

        subtotal = precio * cantidad

        producto_carrito = {

            "codigo": producto["codigo"],

            "nombre": producto["nombre"],

            "cantidad": cantidad,

            "precio": precio,

            "subtotal": subtotal
        }

        self.carrito.append(
            producto_carrito
        )

        self.actualizar_tabla()

    def actualizar_tabla(self):

        self.tabla.setRowCount(
            len(self.carrito)
        )

        total = 0

        for fila, producto in enumerate(
            self.carrito
        ):

            datos = [

                producto["codigo"],

                producto["nombre"],

                str(producto["cantidad"]),

                f"${producto['precio']:,.2f}",

                f"${producto['subtotal']:,.2f}"
            ]

            total += producto["subtotal"]

            for columna, valor in enumerate(
                datos
            ):

                item = QTableWidgetItem(
                    valor
                )

                item.setTextAlignment(
                    Qt.AlignCenter
                )

                self.tabla.setItem(
                    fila,
                    columna,
                    item
                )

                # =========================
                # BOTON ELIMINAR
                # =========================

                btn_eliminar = QPushButton("✖")

                btn_eliminar.setFixedWidth(40)

                btn_eliminar.clicked.connect(
                    lambda _, f=fila:
                    self.eliminar_producto(f)
                )

                self.tabla.setCellWidget(
                    fila,
                    5,
                    btn_eliminar
                )

                self.label_total.setText(
                    f"TOTAL: ${total:,.2f}"
                )

    def guardar_venta(self):

        if not self.carrito:

            QMessageBox.warning(
                self,
                "Error",
                "Agregue productos"
            )

            return

        cliente_index = (
            self.combo_clientes.currentIndex()
        )

        cliente = (
            self.clientes[cliente_index]
        )

        total = 0

        for producto in self.carrito:

            total += producto["subtotal"]

        venta = (
            VentaService.crear_venta(
                cliente
            )
        )

        venta["productos"] = self.carrito

        venta["subtotal"] = total

        venta["total"] = total

        VentaService.agregar_venta(
            venta
        )

        QMessageBox.information(
            self,
            "Éxito",
            "Cotización guardada"
        )

        self.accept()


    def eliminar_producto(self, fila):

        self.carrito.pop(fila)

        self.actualizar_tabla()