import shutil
import os


from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QFrame,
    QFileDialog,
    QMessageBox,
    QComboBox
)

from PySide6.QtCore import Qt

from app.services.config_services import ConfigService


class ConfigWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.logo_path = ""

        self.setWindowTitle("Configuración Inicial")
        self.resize(1000, 700)

        self.init_ui()

    def init_ui(self):

        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)

        # Tarjeta central
        card = QFrame()
        card.setFixedWidth(500)
        card.setObjectName("card")

        card_layout = QVBoxLayout()
        card_layout.setSpacing(15)

        # Título
        titulo = QLabel("Sistema de Gestión")
        titulo.setObjectName("titulo")
        titulo.setAlignment(Qt.AlignCenter)

        subtitulo = QLabel("Configuración inicial de empresa")
        subtitulo.setObjectName("subtitulo")
        subtitulo.setAlignment(Qt.AlignCenter)

        # Inputs
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre empresa")

        self.input_direccion = QLineEdit()
        self.input_direccion.setPlaceholderText("Dirección")

        self.input_ciudad = QLineEdit()
        self.input_ciudad.setPlaceholderText("Ciudad")

        self.input_provincia = QLineEdit()
        self.input_provincia.setPlaceholderText("Provincia")

        self.input_telefono = QLineEdit()
        self.input_telefono.setPlaceholderText("Teléfono")

        self.input_email = QLineEdit()
        self.input_email.setPlaceholderText("Correo electrónico")

        self.input_cuit = QLineEdit()
        self.input_cuit.setPlaceholderText("CUIT")

        self.input_web = QLineEdit()
        self.input_web.setPlaceholderText("Página web")

        # Moneda
        self.combo_moneda = QComboBox()
        self.combo_moneda.addItems([
            "ARS",
            "USD",
            "EUR"
        ])

        # Botón logo
        self.btn_logo = QPushButton("Seleccionar Logo")
        self.btn_logo.clicked.connect(self.seleccionar_logo)

        # Botón guardar
        self.btn_guardar = QPushButton("Guardar configuración")
        self.btn_guardar.clicked.connect(self.guardar_configuracion)

        # Agregar widgets
        card_layout.addWidget(titulo)
        card_layout.addWidget(subtitulo)

        card_layout.addSpacing(15)

        card_layout.addWidget(self.input_nombre)
        card_layout.addWidget(self.input_direccion)
        card_layout.addWidget(self.input_ciudad)
        card_layout.addWidget(self.input_provincia)
        card_layout.addWidget(self.input_telefono)
        card_layout.addWidget(self.input_email)
        card_layout.addWidget(self.input_cuit)
        card_layout.addWidget(self.input_web)
        card_layout.addWidget(self.combo_moneda)

        card_layout.addWidget(self.btn_logo)

        card_layout.addSpacing(10)

        card_layout.addWidget(self.btn_guardar)

        card.setLayout(card_layout)

        main_layout.addWidget(card)

        self.setLayout(main_layout)

        # Estilos
        self.setStyleSheet("""

            QWidget {
                background-color: #121212;
                color: white;
                font-family: Segoe UI;
            }

            #card {
                background-color: #1e1e1e;
                border-radius: 15px;
                padding: 30px;
            }

            #titulo {
                font-size: 28px;
                font-weight: bold;
            }

            #subtitulo {
                font-size: 14px;
                color: #aaaaaa;
            }

            QLineEdit, QComboBox {
                background-color: #2b2b2b;
                border: 1px solid #3d3d3d;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
            }

            QLineEdit:focus {
                border: 1px solid #3a86ff;
            }

            QPushButton {
                background-color: #3a86ff;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #5390ff;
            }

        """)

    def seleccionar_logo(self):

        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Logo",
            "",
            "Imágenes (*.png *.jpg *.jpeg)"
        )

        if archivo:

            # Crear carpeta assets si no existe
            os.makedirs("assets", exist_ok=True)

            # Obtener extensión
            extension = os.path.splitext(archivo)[1]

            # Ruta destino
            destino = f"assets/logo_empresa{extension}"

            # Copiar logo
            shutil.copy(archivo, destino)

            # Guardar nueva ruta
            self.logo_path = destino

            QMessageBox.information(
                self,
                "Logo",
                "Logo guardado correctamente"
            )

    def guardar_configuracion(self):

        datos = {
            "empresa": {
                "nombre": self.input_nombre.text(),
                "direccion": self.input_direccion.text(),
                "ciudad": self.input_ciudad.text(),
                "provincia": self.input_provincia.text(),
                "telefono": self.input_telefono.text(),
                "email": self.input_email.text(),
                "cuit": self.input_cuit.text(),
                "web": self.input_web.text(),
                "moneda": self.combo_moneda.currentText(),
                "logo": self.logo_path
            }
        }

        ConfigService.guardar_configuracion(datos)

        QMessageBox.information(
            self,
            "Éxito",
            "Configuración guardada correctamente"
        )

        # Abrir dashboard
        from app.ui.dashboard.dashboard_windown import DashboardWindow

        self.dashboard = DashboardWindow()
        self.dashboard.show()

        # Cerrar ventana actual
        self.close()