from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QComboBox
)

from PySide6.QtGui import QDoubleValidator

from app.services.producto_service import ProductoService


class NuevoProductoDialog(QDialog):

    def __init__(self, producto=None):
        super().__init__()

        self.producto = producto

        self.setWindowTitle("Producto")

        self.resize(400, 550)

        self.init_ui()

        # Si estamos editando
        if self.producto:

            self.cargar_datos()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # TITULO
        # =========================

        titulo = QLabel("Producto")

        titulo.setObjectName("titulo")

        # =========================
        # CODIGO
        # =========================

        self.label_codigo = QLabel()

        self.label_codigo.setObjectName(
            "codigoProducto"
        )

        if self.producto:

            self.codigo_producto = (
                self.producto["codigo"]
            )

        else:

            self.codigo_producto = (
                ProductoService.generar_id()
            )

        self.label_codigo.setText(
            f"ID: {self.codigo_producto}"
        )

        # =========================
        # NOMBRE
        # =========================

        self.input_nombre = QLineEdit()

        self.input_nombre.setPlaceholderText(
            "Nombre producto"
        )

        # =========================
        # CATEGORIAS
        # =========================

        self.input_categoria = QComboBox()

        self.input_categoria.addItems([
            "Construcción",
            "Electricidad",
            "Plomería",
            "Pintura",
            "Herramientas",
            "Hierros",
            "Sanitarios",
            "Otros"
        ])

        # =========================
        # STOCK
        # =========================

        self.input_stock = QLineEdit()

        self.input_stock.setPlaceholderText(
            "Stock"
        )

        # =========================
        # PRECIO COMPRA
        # =========================

        self.input_compra = QLineEdit()

        self.input_compra.setPlaceholderText(
            "Precio compra"
        )

        self.input_compra.setValidator(
            QDoubleValidator()
        )

        self.input_compra.editingFinished.connect(
            lambda: self.formatear_precio(
                self.input_compra
            )
        )

        # =========================
        # PRECIO VENTA
        # =========================

        self.input_venta = QLineEdit()

        self.input_venta.setPlaceholderText(
            "Precio venta"
        )

        self.input_venta.setValidator(
            QDoubleValidator()
        )

        self.input_venta.editingFinished.connect(
            lambda: self.formatear_precio(
                self.input_venta
            )
        )

        # =========================
        # BOTON GUARDAR
        # =========================

        btn_guardar = QPushButton(
            "Guardar Producto"
        )

        btn_guardar.clicked.connect(
            self.guardar_producto
        )

        # =========================
        # AGREGAR WIDGETS
        # =========================

        layout.addWidget(titulo)

        layout.addWidget(self.label_codigo)

        layout.addWidget(self.input_nombre)

        layout.addWidget(self.input_categoria)

        layout.addWidget(self.input_stock)

        layout.addWidget(self.input_compra)

        layout.addWidget(self.input_venta)

        layout.addSpacing(20)

        layout.addWidget(btn_guardar)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        
    def cargar_datos(self):

        

        self.input_nombre.setText(
            self.producto["nombre"]
        )

        self.input_categoria.setCurrentText(
            self.producto["categoria"]
        )

        self.input_stock.setText(
            self.producto["stock"]
        )

        self.input_compra.setText(
            self.producto["compra"]
        )

        self.input_venta.setText(
            self.producto["venta"]
        )

    def guardar_producto(self):

        codigo = self.codigo_producto

        nombre = self.input_nombre.text().strip()

        categoria = self.input_categoria.currentText()

        stock = self.input_stock.text().strip()

        compra = (
            self.input_compra.text()
            .replace(",", "")
            .strip()
        )

        venta = (
            self.input_venta.text()
            .replace(",", "")
            .strip()
        )

        # =========================
        # VALIDAR CAMPOS VACIOS
        # =========================

        if (
            not codigo
            or not nombre
            or not stock
            or not compra
            or not venta
        ):

            QMessageBox.warning(
                self,
                "Error",
                "Todos los campos son obligatorios"
            )

            return

        # =========================
        # VALIDAR STOCK
        # =========================

        if not stock.isdigit():

            QMessageBox.warning(
                self,
                "Error",
                "El stock debe ser numérico"
            )

            return

        # =========================
        # VALIDAR PRECIOS
        # =========================

        try:

            compra_float = float(compra)

            venta_float = float(venta)

        except:

            QMessageBox.warning(
                self,
                "Error",
                "Los precios deben ser numéricos"
            )

            return

        # =========================
        # VALIDAR GANANCIA
        # =========================

        if venta_float <= compra_float:

            QMessageBox.warning(
                self,
                "Error",
                "El precio de venta debe ser mayor al precio de compra"
            )

            return

        # =========================
        # VALIDAR CODIGO DUPLICADO
        # =========================

        productos = ProductoService.obtener_productos()

        for producto_existente in productos:

            # EDITANDO
            if self.producto:

                if (
                    producto_existente["codigo"]
                    == codigo
                    and
                    codigo != self.producto["codigo"]
                ):

                    QMessageBox.warning(
                        self,
                        "Error",
                        "El código ya existe"
                    )

                    return

            # CREANDO
            else:

                if producto_existente["codigo"] == codigo:

                    QMessageBox.warning(
                        self,
                        "Error",
                        "El código ya existe"
                    )

                    return

        # =========================
        # PRODUCTO
        # =========================

        producto = {
            "codigo": codigo,
            "nombre": nombre,
            "categoria": categoria,
            "stock": stock,
            "compra": compra,
            "venta": venta
        }

        # =========================
        # EDITAR
        # =========================

        if self.producto:

            ProductoService.actualizar_producto(
                self.producto["codigo"],
                producto
            )

        # =========================
        # CREAR
        # =========================

        else:

            ProductoService.agregar_producto(
                producto
            )

        QMessageBox.information(
            self,
            "Éxito",
            "Producto guardado correctamente"
        )

        self.accept()

    def formatear_precio(self, input_precio):

        texto = input_precio.text()

        if not texto:

            return

        try:

            numero = float(texto)

            texto_formateado = (
                f"{numero:,.2f}"
            )

            input_precio.setText(
                texto_formateado
            )

        except:

            pass