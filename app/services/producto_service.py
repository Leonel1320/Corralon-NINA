import json
import os


RUTA_PRODUCTOS = "data/productos.json"


class ProductoService:

    @staticmethod
    def obtener_productos():

        if not os.path.exists(RUTA_PRODUCTOS):
            return []

        with open(
            RUTA_PRODUCTOS,
            "r",
            encoding="utf-8"
        ) as archivo:

            return json.load(archivo)

    @staticmethod
    def guardar_productos(productos):

        os.makedirs("data", exist_ok=True)

        with open(
            RUTA_PRODUCTOS,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                productos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def agregar_producto(producto):

        productos = ProductoService.obtener_productos()

        productos.append(producto)

        ProductoService.guardar_productos(
            productos
        )

    @staticmethod
    def eliminar_producto(codigo):

        productos = ProductoService.obtener_productos()

        productos_filtrados = []

        for producto in productos:

            if producto["codigo"] != codigo:

                productos_filtrados.append(
                    producto
                )

        ProductoService.guardar_productos(
            productos_filtrados
        )

    @staticmethod
    def actualizar_producto(
        codigo_original,
        producto_actualizado
    ):

        productos = ProductoService.obtener_productos()

        for i, producto in enumerate(productos):

            if producto["codigo"] == codigo_original:

                productos[i] = producto_actualizado

        ProductoService.guardar_productos(
            productos
        )

    @staticmethod
    def generar_id():

        productos = ProductoService.obtener_productos()

        if not productos:

            return "PROD-001"

        ultimo = productos[-1]["codigo"]

        numero = int(
            ultimo.split("-")[1]
        )

        nuevo_numero = numero + 1

        return f"PROD-{nuevo_numero:03d}"
        
    def descontar_stock(
        codigo,
        cantidad
    ):

        productos = (
            ProductoService.obtener_productos()
        )

        for producto in productos:

            if producto["codigo"] == codigo:

                stock_actual = int(
                    producto["stock"]
                )

                producto["stock"] = str(
                    stock_actual - cantidad
                )

        ProductoService.guardar_productos(
            productos
        )

    @staticmethod
    def devolver_stock(
        codigo,
        cantidad
    ):

        productos = (
            ProductoService.obtener_productos()
        )

        for producto in productos:

            if producto["codigo"] == codigo:

                stock_actual = int(
                    producto["stock"]
                )

                producto["stock"] = str(
                    stock_actual + cantidad
                )

        ProductoService.guardar_productos(
            productos
        )