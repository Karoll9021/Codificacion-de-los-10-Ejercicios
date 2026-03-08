from formaGeometrica import formaGeometrica
import math

class Circulo(formaGeometrica):
    def __init__(self, color, radio):
        super().__init__(color)
        self.__pi = math.pi
        self.__radio = radio

    def get_pi(self):
        return self.__pi

    def get_radio(self):
        return self.__radio
    def set_radio(self, radio):
        self.__radio = radio

    def calcularArea(self):
        return round(self.__pi * self.__radio ** 2, 2)