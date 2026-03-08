from Vehiculo import Vehiculo

class Terrestres(Vehiculo):
    def __init__(self, marca, modelo, capacidadPasajeros, numeroRuedas):
        super().__init__(marca, modelo, capacidadPasajeros)
        self.__numeroRuedas = numeroRuedas

    def get_numeroRuedas(self):
        return self.__numeroRuedas
    def set_numeroRuedas(self, numeroRuedas):
        self.__numeroRuedas = numeroRuedas

    def frenar(self):
        print(f"El {self.get_marca()} {self.get_modelo()} esta frenando.")

    def mover(self):
        print(f"El {self.get_marca()} {self.get_modelo()} rueda sobre {self.__numeroRuedas} ruedas.")

    def __str__(self):
        return super().__str__() + f" | Ruedas: {self.__numeroRuedas}"