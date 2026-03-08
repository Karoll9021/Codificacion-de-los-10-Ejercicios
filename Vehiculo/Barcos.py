from Vehiculo import Vehiculo

class Barcos(Vehiculo):
    def __init__(self, marca, modelo, capacidadPasajeros, tipoPropulsion):
        super().__init__(marca, modelo, capacidadPasajeros)
        self.__tipoPropulsion = tipoPropulsion

    def get_tipoPropulsion(self):
        return self.__tipoPropulsion
    def set_tipoPropulsion(self, tipoPropulsion):
        self.__tipoPropulsion = tipoPropulsion

    def anclar(self):
        print(f"El {self.get_marca()} {self.get_modelo()} esta anclando.")

    def mover(self):
        print(f"El {self.get_marca()} {self.get_modelo()} navega con propulsion {self.__tipoPropulsion}.")

    def __str__(self):
        return super().__str__() + f" | Propulsion: {self.__tipoPropulsion}"