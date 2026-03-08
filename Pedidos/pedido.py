class Pedido:
    def __init__(self, cliente, fecha):
        self.__cliente = cliente
        self.__fecha = fecha
        self.__items = []
        self.__total = 0

    def get_cliente(self):
        return self.__cliente
    def set_cliente(self, cliente):
        self.__cliente = cliente

    def get_fecha(self):
        return self.__fecha
    def set_fecha(self, fecha):
        self.__fecha = fecha

    def get_total(self):
        return self.__total

    def get_items(self):
        return self.__items

    def agregarProducto(self, producto):
        self.__items.append(producto)
        self.__total += producto.get_precio()
        print(f"{self.__cliente.get_nombre()} agrego {producto.get_nombre()} al pedido.")

    def __str__(self):
        return f"Pedido | Cliente: {self.__cliente.get_nombre()} | Fecha: {self.__fecha} | Items: {len(self.__items)} | Total: {self.__total}"
