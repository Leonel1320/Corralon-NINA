from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QStackedWidget
)

from app.services.config_services import ConfigService
from app.ui.products.productos_page import ProductosPage


class DashboardWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Cargar configuración
        self.config = ConfigService.cargar_configuracion()

        self.setWindowTitle("Sistema de Gestión")
        self.resize(1400, 800)

        self.init_ui()

    def init_ui(self):

        # =========================
        # LAYOUT PRINCIPAL
        # =========================

        main_layout = QHBoxLayout()

        # =========================
        # SIDEBAR
        # =========================

        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setObjectName("sidebar")

        sidebar_layout = QVBoxLayout()

        # Nombre empresa
        nombre_empresa = "Sistema"

        if self.config:
            nombre_empresa = self.config["empresa"]["nombre"]

        logo = QLabel(nombre_empresa)
        logo.setObjectName("logo")

        # Botones
        btn_inicio = QPushButton("Inicio")
        btn_productos = QPushButton("Productos")
        btn_ventas = QPushButton("Ventas")
        btn_clientes = QPushButton("Clientes")
        btn_caja = QPushButton("Caja")
        btn_reportes = QPushButton("Reportes")
        btn_config = QPushButton("Configuración")

        # =========================
        # CONEXIONES
        # =========================

        btn_inicio.clicked.connect(
            lambda: self.stack.setCurrentIndex(0)
        )

        btn_productos.clicked.connect(
            lambda: self.stack.setCurrentIndex(1)
        )

        # =========================
        # SIDEBAR LAYOUT
        # =========================

        sidebar_layout.addWidget(logo)
        sidebar_layout.addSpacing(30)

        sidebar_layout.addWidget(btn_inicio)
        sidebar_layout.addWidget(btn_productos)
        sidebar_layout.addWidget(btn_ventas)
        sidebar_layout.addWidget(btn_clientes)
        sidebar_layout.addWidget(btn_caja)
        sidebar_layout.addWidget(btn_reportes)
        sidebar_layout.addWidget(btn_config)

        sidebar_layout.addStretch()

        sidebar.setLayout(sidebar_layout)

        # =========================
        # CONTENIDO
        # =========================

        content = QFrame()
        content.setObjectName("content")

        content_layout = QVBoxLayout()

        # STACK
        self.stack = QStackedWidget()

        # =========================
        # PAGINA INICIO
        # =========================

        inicio_page = QWidget()

        inicio_layout = QVBoxLayout()

        titulo = QLabel("Dashboard")
        titulo.setObjectName("titulo")

        subtitulo = QLabel(
            "Bienvenido al sistema de gestión"
        )

        subtitulo.setObjectName("subtitulo")

        # Cards
        cards_layout = QHBoxLayout()

        card1 = self.crear_card(
            "Ventas del día",
            "$0"
        )

        card2 = self.crear_card(
            "Productos",
            "0"
        )

        card3 = self.crear_card(
            "Clientes",
            "0"
        )

        cards_layout.addWidget(card1)
        cards_layout.addWidget(card2)
        cards_layout.addWidget(card3)

        inicio_layout.addWidget(titulo)
        inicio_layout.addWidget(subtitulo)

        inicio_layout.addSpacing(20)

        inicio_layout.addLayout(cards_layout)

        inicio_layout.addStretch()

        inicio_page.setLayout(inicio_layout)

        # =========================
        # PAGINA PRODUCTOS
        # =========================

        productos_page = ProductosPage()

        # =========================
        # AGREGAR PAGINAS
        # =========================

        self.stack.addWidget(inicio_page)
        self.stack.addWidget(productos_page)

        # =========================
        # AGREGAR STACK
        # =========================

        content_layout.addWidget(self.stack)

        content.setLayout(content_layout)

        # =========================
        # AGREGAR AL LAYOUT
        # =========================

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

        self.setLayout(main_layout)

        # =========================
        # ESTILOS
        # =========================

        self.setStyleSheet("""

            QWidget {
                background-color: #121212;
                color: white;
                font-family: Segoe UI;
                font-size: 14px;
            }

            #sidebar {
                background-color: #1a1a1a;
                border-right: 1px solid #2d2d2d;
                padding: 20px;
            }

            #logo {
                font-size: 22px;
                font-weight: bold;
            }

            QPushButton {
                background-color: transparent;
                border: none;
                text-align: left;
                padding: 12px;
                border-radius: 8px;
                font-size: 14px;
                color: white;
            }

            QPushButton:hover {
                background-color: #2d2d2d;
            }

            #content {
                padding: 30px;
            }

            #titulo {
                font-size: 28px;
                font-weight: bold;
            }

            #subtitulo {
                color: #aaaaaa;
                font-size: 14px;
            }

            #card {
                background-color: #1e1e1e;
                border-radius: 15px;
                padding: 20px;
            }

            #card_titulo {
                font-size: 14px;
                color: #aaaaaa;
            }

            #card_valor {
                font-size: 26px;
                font-weight: bold;
            }

        """)

    def crear_card(self, titulo, valor):

        card = QFrame()
        card.setObjectName("card")

        card.setFixedHeight(150)

        layout = QVBoxLayout()

        label_titulo = QLabel(titulo)
        label_titulo.setObjectName("card_titulo")

        label_valor = QLabel(valor)
        label_valor.setObjectName("card_valor")

        layout.addWidget(label_titulo)

        layout.addSpacing(10)

        layout.addWidget(label_valor)

        layout.addStretch()

        card.setLayout(layout)

        return card