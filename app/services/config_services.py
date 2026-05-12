import json
import os


RUTA_CONFIG = "data/config_empresa.json"


class ConfigService:

    @staticmethod
    def guardar_configuracion(datos):

        os.makedirs("data", exist_ok=True)

        with open(RUTA_CONFIG, "w", encoding="utf-8") as archivo:
            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def cargar_configuracion():

        if not os.path.exists(RUTA_CONFIG):
            return None

        with open(RUTA_CONFIG, "r", encoding="utf-8") as archivo:
            return json.load(archivo)