from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)

from app.services.cliente_service import (
    ClienteService
)


class NuevoClienteDialog(QDialog):

    def __init__(self, cliente=None):
        super().__init__()

        self.cliente = cliente

        self.setWindowTitle(
            "Cliente"
        )

        self.resize(400, 650)

        self.init_ui()

        if self.cliente:

            self.cargar_datos()

    def init_ui(self):

        layout = QVBoxLayout()

        # =========================
        # TITULO
        # =========================

        titulo = QLabel("Cliente")

        titulo.setObjectName("titulo")

        # =========================
        # ID AUTOMATICO
        # =========================

        self.label_id = QLabel()

        self.label_id.setObjectName(
            "clienteId"
        )

        if self.cliente:

            self.cliente_id = (
                self.cliente["id"]
            )

        else:

            self.cliente_id = (
                ClienteService.generar_id()
            )

        self.label_id.setText(
            f"ID: {self.cliente_id}"
        )

        # =========================
        # NOMBRE
        # =========================

        self.input_nombre = QLineEdit()

        self.input_nombre.setPlaceholderText(
            "Nombre"
        )

        # =========================
        # APELLIDO
        # =========================

        self.input_apellido = QLineEdit()

        self.input_apellido.setPlaceholderText(
            "Apellido"
        )

        # =========================
        # DNI / CUIT
        # =========================

        self.input_documento = QLineEdit()

        self.input_documento.setPlaceholderText(
            "DNI / CUIT"
        )

        # =========================
        # TELEFONO
        # =========================

        self.input_telefono = QLineEdit()

        self.input_telefono.setPlaceholderText(
            "Teléfono"
        )

        # =========================
        # EMAIL
        # =========================

        self.input_email = QLineEdit()

        self.input_email.setPlaceholderText(
            "Email"
        )

        # =========================
        # DIRECCION
        # =========================

        self.input_direccion = QLineEdit()

        self.input_direccion.setPlaceholderText(
            "Dirección"
        )

        # =========================
        # OBSERVACIONES
        # =========================

        self.input_observaciones = QLineEdit()

        self.input_observaciones.setPlaceholderText(
            "Observaciones"
        )

        # =========================
        # BOTON
        # =========================

        btn_guardar = QPushButton(
            "Guardar Cliente"
        )

        btn_guardar.clicked.connect(
            self.guardar_cliente
        )

        # =========================
        # AGREGAR WIDGETS
        # =========================

        layout.addWidget(titulo)

        layout.addWidget(self.label_id)

        layout.addWidget(self.input_nombre)

        layout.addWidget(self.input_apellido)

        layout.addWidget(
            self.input_documento
        )

        layout.addWidget(
            self.input_telefono
        )

        layout.addWidget(
            self.input_email
        )

        layout.addWidget(
            self.input_direccion
        )

        layout.addWidget(
            self.input_observaciones
        )

        layout.addSpacing(20)

        layout.addWidget(btn_guardar)

        self.setLayout(layout)

        # =========================
        # ESTILOS
        # =========================

        

    def cargar_datos(self):

        self.input_nombre.setText(
            self.cliente["nombre"]
        )

        self.input_apellido.setText(
            self.cliente["apellido"]
        )

        self.input_documento.setText(
            self.cliente["documento"]
        )

        self.input_telefono.setText(
            self.cliente["telefono"]
        )

        self.input_email.setText(
            self.cliente["email"]
        )

        self.input_direccion.setText(
            self.cliente["direccion"]
        )

        self.input_observaciones.setText(
            self.cliente["observaciones"]
        )

    def guardar_cliente(self):

        nombre = (
            self.input_nombre.text().strip()
        )

        apellido = (
            self.input_apellido.text().strip()
        )

        documento = (
            self.input_documento.text().strip()
        )

        telefono = (
            self.input_telefono.text().strip()
        )

        email = (
            self.input_email.text().strip()
        )

        direccion = (
            self.input_direccion.text().strip()
        )

        observaciones = (
            self.input_observaciones.text().strip()
        )

        # =========================
        # VALIDAR CAMPOS
        # =========================

        if (
            not nombre
            or not apellido
            or not documento
            or not telefono
        ):

            QMessageBox.warning(
                self,
                "Error",
                "Complete los campos obligatorios"
            )

            return

        # =========================
        # VALIDAR EMAIL
        # =========================

        if email:

            if "@" not in email:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Email inválido"
                )

                return

        # =========================
        # CLIENTE
        # =========================

        cliente = {
            "id": self.cliente_id,
            "nombre": nombre,
            "apellido": apellido,
            "documento": documento,
            "telefono": telefono,
            "email": email,
            "direccion": direccion,
            "observaciones": observaciones
        }

        # =========================
        # EDITAR
        # =========================

        if self.cliente:

            ClienteService.actualizar_cliente(
                self.cliente["id"],
                cliente
            )

        # =========================
        # CREAR
        # =========================

        else:

            ClienteService.agregar_cliente(
                cliente
            )

        QMessageBox.information(
            self,
            "Éxito",
            "Cliente guardado correctamente"
        )

        self.accept()