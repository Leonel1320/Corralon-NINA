import qtawesome as qta

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QStackedWidget,
    QSizePolicy
)

from app.services.config_services import (
    ConfigService
)

from app.ui.products.productos_page import (
    ProductosPage
)

from app.ui.clientes.clientes_page import (
    ClientesPage
)

from app.ui.ventas.ventas_page import (
    VentasPage
)


class DashboardWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.config = (
            ConfigService.cargar_configuracion()
        )

        self.setWindowTitle(
            "Corralón NINA"
        )

        self.resize(1600, 900)

        self.init_ui()

    def init_ui(self):

        # =====================================================
        # LAYOUT PRINCIPAL
        # =====================================================

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        main_layout.setSpacing(0)

        # =====================================================
        # SIDEBAR
        # =====================================================

        sidebar = QFrame()

        sidebar.setObjectName(
            "sidebar"
        )

        sidebar.setFixedWidth(260)

        sidebar_layout = QVBoxLayout()

        sidebar_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        sidebar_layout.setSpacing(10)

        # =====================================================
        # LOGO
        # =====================================================

        nombre_empresa = "Corralón"

        if self.config:

            nombre_empresa = (
                self.config["empresa"]["nombre"]
            )

        logo = QLabel(
            nombre_empresa
        )

        logo.setObjectName(
            "logo"
        )

        # =====================================================
        # BOTONES MENU
        # =====================================================

        btn_inicio = QPushButton(
            " Dashboard"
        )

        btn_inicio.setIcon(

            qta.icon(
                "fa5s.home",
                color="white"
            )
        )

        btn_productos = QPushButton(
            " Productos"
        )

        btn_productos.setIcon(

            qta.icon(
                "fa5s.box",
                color="white"
            )
        )

        btn_clientes = QPushButton(
            " Clientes"
        )

        btn_clientes.setIcon(

            qta.icon(
                "fa5s.users",
                color="white"
            )
        )

        btn_ventas = QPushButton(
            " Cotizaciones"
        )

        btn_ventas.setIcon(

            qta.icon(
                "fa5s.file-invoice-dollar",
                color="white"
            )
        )

        btn_caja = QPushButton(
            " Caja"
        )

        btn_caja.setIcon(

            qta.icon(
                "fa5s.cash-register",
                color="white"
            )
        )

        btn_reportes = QPushButton(
            " Reportes"
        )

        btn_reportes.setIcon(

            qta.icon(
                "fa5s.chart-line",
                color="white"
            )
        )

        btn_config = QPushButton(
            " Configuración"
        )

        btn_config.setIcon(

            qta.icon(
                "fa5s.cog",
                color="white"
            )
        )

        # =====================================================
        # CONEXIONES
        # =====================================================

        btn_inicio.clicked.connect(
            lambda:
            self.stack.setCurrentIndex(0)
        )

        btn_productos.clicked.connect(
            lambda:
            self.stack.setCurrentIndex(1)
        )

        btn_clientes.clicked.connect(
            lambda:
            self.stack.setCurrentIndex(2)
        )

        btn_ventas.clicked.connect(
            lambda:
            self.stack.setCurrentIndex(3)
        )

        # =====================================================
        # SIDEBAR LAYOUT
        # =====================================================

        sidebar_layout.addWidget(
            logo
        )

        sidebar_layout.addSpacing(30)

        sidebar_layout.addWidget(
            btn_inicio
        )

        sidebar_layout.addWidget(
            btn_productos
        )

        sidebar_layout.addWidget(
            btn_clientes
        )

        sidebar_layout.addWidget(
            btn_ventas
        )

        sidebar_layout.addWidget(
            btn_caja
        )

        sidebar_layout.addWidget(
            btn_reportes
        )

        sidebar_layout.addWidget(
            btn_config
        )

        sidebar_layout.addStretch()

        # =====================================================
        # USUARIO
        # =====================================================

        user_card = QFrame()

        user_card.setObjectName(
            "card"
        )

        user_layout = QVBoxLayout()

        user_name = QLabel(
            "Administrador"
        )

        user_name.setStyleSheet(
            "font-weight: bold;"
        )

        user_role = QLabel(
            "Sistema"
        )

        user_role.setStyleSheet(
            "color: #94a3b8;"
        )

        user_layout.addWidget(
            user_name
        )

        user_layout.addWidget(
            user_role
        )

        user_card.setLayout(
            user_layout
        )

        sidebar_layout.addWidget(
            user_card
        )

        sidebar.setLayout(
            sidebar_layout
        )

        # =====================================================
        # CONTENIDO
        # =====================================================

        content = QFrame()

        content_layout = QVBoxLayout()

        content_layout.setContentsMargins(
            30,
            30,
            30,
            30
        )

        # =====================================================
        # STACK
        # =====================================================

        self.stack = QStackedWidget()

        # =====================================================
        # DASHBOARD
        # =====================================================

        dashboard_page = QWidget()

        dashboard_layout = QVBoxLayout()

        dashboard_layout.setSpacing(20)

        # TITULO
        titulo = QLabel(
            "Dashboard"
        )

        titulo.setObjectName(
            "titulo"
        )

        subtitulo = QLabel(
            "Bienvenido al sistema de gestión"
        )

        subtitulo.setObjectName(
            "subtitulo"
        )

        # =====================================================
        # CARDS
        # =====================================================

        cards_layout = QHBoxLayout()

        cards_layout.setSpacing(20)

        card1 = self.crear_card(
            "Ventas del día",
            "$250.000",
            "fa5s.chart-line"
        )

        card2 = self.crear_card(
            "Productos",
            "124",
            "fa5s.box"
        )

        card3 = self.crear_card(
            "Clientes",
            "48",
            "fa5s.users"
        )

        cards_layout.addWidget(
            card1
        )

        cards_layout.addWidget(
            card2
        )

        cards_layout.addWidget(
            card3
        )

        # =====================================================
        # ACTIVIDAD
        # =====================================================

        actividad = QFrame()

        actividad.setObjectName(
            "card"
        )

        actividad_layout = QVBoxLayout()

        actividad_titulo = QLabel(
            "Actividad reciente"
        )

        actividad_titulo.setStyleSheet(
            """
            font-size: 18px;
            font-weight: bold;
            """
        )

        actividad_layout.addWidget(
            actividad_titulo
        )

        actividad_layout.addSpacing(10)

        actividad_layout.addWidget(
            QLabel(
                "• Venta V-001 confirmada"
            )
        )

        actividad_layout.addWidget(
            QLabel(
                "• Nuevo cliente agregado"
            )
        )

        actividad_layout.addWidget(
            QLabel(
                "• Producto actualizado"
            )
        )

        actividad_layout.addStretch()

        actividad.setLayout(
            actividad_layout
        )

        # =====================================================
        # AGREGAR
        # =====================================================

        dashboard_layout.addWidget(
            titulo
        )

        dashboard_layout.addWidget(
            subtitulo
        )

        dashboard_layout.addSpacing(10)

        dashboard_layout.addLayout(
            cards_layout
        )

        dashboard_layout.addWidget(
            actividad
        )

        dashboard_layout.addStretch()

        dashboard_page.setLayout(
            dashboard_layout
        )

        # =====================================================
        # PAGINAS
        # =====================================================

        productos_page = ProductosPage()

        clientes_page = ClientesPage()

        ventas_page = VentasPage()

        # =====================================================
        # STACK
        # =====================================================

        self.stack.addWidget(
            dashboard_page
        )

        self.stack.addWidget(
            productos_page
        )

        self.stack.addWidget(
            clientes_page
        )

        self.stack.addWidget(
            ventas_page
        )

        content_layout.addWidget(
            self.stack
        )

        content.setLayout(
            content_layout
        )

        # =====================================================
        # MAIN
        # =====================================================

        main_layout.addWidget(
            sidebar
        )

        main_layout.addWidget(
            content
        )

        self.setLayout(
            main_layout
        )

    # =====================================================
    # CARD
    # =====================================================

    def crear_card(
        self,
        titulo,
        valor,
        icono
    ):

        card = QFrame()

        card.setObjectName(
            "card"
        )

        card.setMinimumHeight(
            170
        )

        layout = QVBoxLayout()

        layout.setSpacing(15)

        # TOP
        top_layout = QHBoxLayout()

        label_titulo = QLabel(
            titulo
        )

        label_titulo.setObjectName(
            "card_titulo"
        )

        icon = QLabel()

        icon.setPixmap(

            qta.icon(
                icono,
                color="#3b82f6"
            ).pixmap(24, 24)
        )

        top_layout.addWidget(
            label_titulo
        )

        top_layout.addStretch()

        top_layout.addWidget(
            icon
        )

        # VALOR
        label_valor = QLabel(
            valor
        )

        label_valor.setObjectName(
            "card_valor"
        )

        layout.addLayout(
            top_layout
        )

        layout.addWidget(
            label_valor
        )

        layout.addStretch()

        card.setLayout(
            layout
        )

        return card