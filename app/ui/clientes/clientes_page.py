from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QHeaderView
)

from PySide6.QtCore import Qt

from app.services.cliente_service import (
    ClienteService
)

from app.ui.clientes.nuevo_cliente_dialog import (
    NuevoClienteDialog
)


class ClientesPage(QWidget):

    def __init__(self):
        super().__init__()

        self.init_ui()

        self.cargar_clientes()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # HEADER
        # =========================

        header_layout = QHBoxLayout()

        titulo = QLabel("Clientes")

        titulo.setObjectName("titulo")

        btn_nuevo = QPushButton(
            "+ Nuevo Cliente"
        )

        btn_nuevo.clicked.connect(
            self.abrir_modal_cliente
        )

        header_layout.addWidget(titulo)

        header_layout.addStretch()

        header_layout.addWidget(btn_nuevo)

        # =========================
        # BUSCADOR
        # =========================

        self.input_buscar = QLineEdit()

        self.input_buscar.setPlaceholderText(
            "Buscar cliente..."
        )

        self.input_buscar.textChanged.connect(
            self.buscar_cliente
        )

        # =========================
        # TABLA
        # =========================

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(8)

        self.tabla.setHorizontalHeaderLabels([
            "ID",
            "Nombre",
            "Apellido",
            "Documento",
            "Teléfono",
            "Email",
            "Dirección",
            "Acciones"
        ])

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabla.verticalHeader().setVisible(
            False
        )

        self.tabla.setAlternatingRowColors(
            True
        )

        self.tabla.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        # =========================
        # AGREGAR
        # =========================

        layout.addLayout(header_layout)

        layout.addWidget(self.input_buscar)

        layout.addWidget(self.tabla)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        

    def cargar_clientes(self):

        clientes = ClienteService.obtener_clientes()

        self.tabla.setRowCount(
            len(clientes)
        )

        for fila, cliente in enumerate(clientes):

            datos = [
                cliente["id"],
                cliente["nombre"],
                cliente["apellido"],
                cliente["documento"],
                cliente["telefono"],
                cliente["email"],
                cliente["direccion"]
            ]

            for columna, valor in enumerate(datos):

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
            # BOTONES
            # =========================

            btn_editar = QPushButton("✏")

            btn_editar.setFixedWidth(40)

            btn_editar.clicked.connect(
                lambda _, c=cliente:
                self.editar_cliente(c)
            )

            btn_eliminar = QPushButton("🗑")

            btn_eliminar.setFixedWidth(40)

            btn_eliminar.clicked.connect(
                lambda _, c=cliente:
                self.eliminar_cliente(c)
            )

            acciones_layout = QHBoxLayout()

            acciones_layout.addWidget(
                btn_editar
            )

            acciones_layout.addWidget(
                btn_eliminar
            )

            acciones_layout.setAlignment(
                Qt.AlignCenter
            )

            acciones_widget = QWidget()

            acciones_widget.setLayout(
                acciones_layout
            )

            self.tabla.setCellWidget(
                fila,
                7,
                acciones_widget
            )

    def buscar_cliente(self):

        texto = (
            self.input_buscar.text()
            .lower()
        )

        clientes = (
            ClienteService.obtener_clientes()
        )

        clientes_filtrados = []

        for cliente in clientes:

            if (
                texto in cliente["nombre"].lower()
                or
                texto in cliente["apellido"].lower()
                or
                texto in cliente["documento"].lower()
            ):

                clientes_filtrados.append(
                    cliente
                )

        self.tabla.setRowCount(
            len(clientes_filtrados)
        )

        for fila, cliente in enumerate(
            clientes_filtrados
        ):

            datos = [
                cliente["id"],
                cliente["nombre"],
                cliente["apellido"],
                cliente["documento"],
                cliente["telefono"],
                cliente["email"],
                cliente["direccion"]
            ]

            for columna, valor in enumerate(datos):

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

            btn_editar = QPushButton("✏")

            btn_editar.setFixedWidth(40)

            btn_editar.clicked.connect(
                lambda _, c=cliente:
                self.editar_cliente(c)
            )

            btn_eliminar = QPushButton("🗑")

            btn_eliminar.setFixedWidth(40)

            btn_eliminar.clicked.connect(
                lambda _, c=cliente:
                self.eliminar_cliente(c)
            )

            acciones_layout = QHBoxLayout()

            acciones_layout.addWidget(
                btn_editar
            )

            acciones_layout.addWidget(
                btn_eliminar
            )

            acciones_layout.setAlignment(
                Qt.AlignCenter
            )

            acciones_widget = QWidget()

            acciones_widget.setLayout(
                acciones_layout
            )

            self.tabla.setCellWidget(
                fila,
                7,
                acciones_widget
            )

    def abrir_modal_cliente(self):

        dialog = NuevoClienteDialog()

        if dialog.exec():

            self.cargar_clientes()

    def editar_cliente(self, cliente):

        dialog = NuevoClienteDialog(
            cliente
        )

        if dialog.exec():

            self.cargar_clientes()

    def eliminar_cliente(self, cliente):

        respuesta = QMessageBox.question(
            self,
            "Eliminar",
            f"¿Eliminar cliente {cliente['nombre']}?"
        )

        if respuesta == QMessageBox.Yes:

            ClienteService.eliminar_cliente(
                cliente["id"]
            )

            self.cargar_clientes()