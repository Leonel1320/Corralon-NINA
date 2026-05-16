import json
import os


RUTA_CLIENTES = "data/clientes.json"


class ClienteService:

    @staticmethod
    def obtener_clientes():

        if not os.path.exists(RUTA_CLIENTES):

            return []

        with open(
            RUTA_CLIENTES,
            "r",
            encoding="utf-8"
        ) as archivo:

            return json.load(archivo)

    @staticmethod
    def guardar_clientes(clientes):

        os.makedirs("data", exist_ok=True)

        with open(
            RUTA_CLIENTES,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                clientes,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def generar_id():

        clientes = ClienteService.obtener_clientes()

        if not clientes:

            return "CLI-001"

        ultimo_id_valido = 0

        for cliente in clientes:

            codigo = cliente.get(
                "id",
                ""
            )

            if codigo.startswith("CLI-"):

                try:

                    numero = int(
                        codigo.split("-")[1]
                    )

                    if numero > ultimo_id_valido:

                        ultimo_id_valido = numero

                except:

                    pass

        nuevo_numero = ultimo_id_valido + 1

        return f"CLI-{nuevo_numero:03d}"

    @staticmethod
    def agregar_cliente(cliente):

        clientes = ClienteService.obtener_clientes()

        clientes.append(cliente)

        ClienteService.guardar_clientes(
            clientes
        )

    @staticmethod
    def eliminar_cliente(cliente_id):

        clientes = ClienteService.obtener_clientes()

        clientes_filtrados = []

        for cliente in clientes:

            if cliente["id"] != cliente_id:

                clientes_filtrados.append(
                    cliente
                )

        ClienteService.guardar_clientes(
            clientes_filtrados
        )

    @staticmethod
    def actualizar_cliente(
        cliente_id,
        cliente_actualizado
    ):

        clientes = ClienteService.obtener_clientes()

        for i, cliente in enumerate(clientes):

            if cliente["id"] == cliente_id:

                clientes[i] = cliente_actualizado

        ClienteService.guardar_clientes(
            clientes
        )