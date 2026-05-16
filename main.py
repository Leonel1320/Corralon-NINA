import sys

from PySide6.QtWidgets import QApplication

from app.services.config_services import ConfigService
from app.ui.styles.globalstyles import (
    GLOBAL_STYLE
)
from app.ui.config_empresa.config_window import ConfigWindow
from app.ui.dashboard.dashboard_windown import DashboardWindow


app = QApplication(sys.argv)
app.setStyleSheet(
    GLOBAL_STYLE
)

# Verificar si existe configuración
config = ConfigService.cargar_configuracion()

# Primera ejecución
if config is None:

    window = ConfigWindow()

# Configuración ya existente
else:

    window = DashboardWindow()

window.show()

sys.exit(app.exec())