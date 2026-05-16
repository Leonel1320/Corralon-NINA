from datetime import datetime
import json
import os


class VentaService:

    FILE_PATH = "data/ventas.json"

    # =========================
    # CREAR ARCHIVO
    # =========================

    @staticmethod
    def inicializar():

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(
            VentaService.FILE_PATH
        ):

            with open(
                VentaService.FILE_PATH,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    [],
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

    # =========================
    # OBTENER VENTAS
    # =========================

    @staticmethod
    def obtener_ventas():

        VentaService.inicializar()

        try:

            with open(
                VentaService.FILE_PATH,
                "r",
                encoding="utf-8"
            ) as archivo:

                contenido = archivo.read().strip()

                if not contenido:

                    return []

                return json.loads(
                    contenido
                )

        except:

            return []

    # =========================
    # GUARDAR VENTA
    # =========================

    @staticmethod
    def guardar_venta(venta):

        ventas = (
            VentaService.obtener_ventas()
        )

        ventas.append(venta)

        with open(
            VentaService.FILE_PATH,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(

                ventas,

                archivo,

                indent=4,

                ensure_ascii=False
            )

    # =========================
    # ACTUALIZAR VENTA
    # =========================

    @staticmethod
    def actualizar_venta(
        venta_id,
        nueva_venta
    ):

        ventas = (
            VentaService.obtener_ventas()
        )

        for i, venta in enumerate(
            ventas
        ):

            if venta["id"] == venta_id:

                ventas[i] = nueva_venta

                break

        with open(
            VentaService.FILE_PATH,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(

                ventas,

                archivo,

                indent=4,

                ensure_ascii=False
            )

    # =========================
    # GENERAR ID
    # =========================

    @staticmethod
    def generar_id():

        ventas = (
            VentaService.obtener_ventas()
        )

        if not ventas:

            return "V-001"

        ultimo = ventas[-1]["id"]

        numero = int(
            ultimo.split("-")[1]
        )

        nuevo = numero + 1

        return f"V-{nuevo:03d}"

    # =========================
    # FECHA ACTUAL
    # =========================

    @staticmethod
    def obtener_fecha():

        return datetime.now().strftime(
            "%d/%m/%Y %H:%M"
        )
    from datetime import datetime
import json
import os


class VentaService:

    FILE_PATH = "data/ventas.json"

    # =========================
    # CREAR ARCHIVO
    # =========================

    @staticmethod
    def inicializar():

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(
            VentaService.FILE_PATH
        ):

            with open(
                VentaService.FILE_PATH,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    [],
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

    # =========================
    # OBTENER VENTAS
    # =========================

    @staticmethod
    def obtener_ventas():

        VentaService.inicializar()

        try:

            with open(
                VentaService.FILE_PATH,
                "r",
                encoding="utf-8"
            ) as archivo:

                contenido = archivo.read().strip()

                if not contenido:

                    return []

                return json.loads(
                    contenido
                )

        except:

            return []

    # =========================
    # GUARDAR VENTA
    # =========================

    @staticmethod
    def guardar_venta(venta):

        ventas = (
            VentaService.obtener_ventas()
        )

        ventas.append(venta)

        with open(
            VentaService.FILE_PATH,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(

                ventas,

                archivo,

                indent=4,

                ensure_ascii=False
            )

    # =========================
    # ACTUALIZAR VENTA
    # =========================

    @staticmethod
    def actualizar_venta(
        venta_id,
        nueva_venta
    ):

        ventas = (
            VentaService.obtener_ventas()
        )

        for i, venta in enumerate(
            ventas
        ):

            if venta["id"] == venta_id:

                ventas[i] = nueva_venta

                break

        with open(
            VentaService.FILE_PATH,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(

                ventas,

                archivo,

                indent=4,

                ensure_ascii=False
            )

    # =========================
    # GENERAR ID
    # =========================

    @staticmethod
    def generar_id():

        ventas = (
            VentaService.obtener_ventas()
        )

        if not ventas:

            return "V-001"

        ultimo = ventas[-1]["id"]

        numero = int(
            ultimo.split("-")[1]
        )

        nuevo = numero + 1

        return f"V-{nuevo:03d}"

    # =========================
    # FECHA ACTUAL
    # =========================

    @staticmethod
    def obtener_fecha():

        return datetime.now().strftime(
            "%d/%m/%Y %H:%M"
        )