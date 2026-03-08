class Vehiculo:
    def __init__(self, marca, modelo, capacidadPasajeros):
        self.__marca = marca
        self.__modelo = modelo
        self.__capacidadPasajeros = capacidadPasajeros

    def get_marca(self):
        return self.__marca
    def set_marca(self, marca):
        self.__marca = marca

    def get_modelo(self):
        return self.__modelo
    def set_modelo(self, modelo):
        self.__modelo = modelo

    def get_capacidadPasajeros(self):
        return self.__capacidadPasajeros
    def set_capacidadPasajeros(self, capacidadPasajeros):
        self.__capacidadPasajeros = capacidadPasajeros

    def mover(self):
        print(f"El {self.__marca} {self.__modelo} se esta moviendo.")

    def __str__(self):
        return f"{type(self).__name__}: {self.__marca} {self.__modelo} | Pasajeros: {self.__capacidadPasajeros}"