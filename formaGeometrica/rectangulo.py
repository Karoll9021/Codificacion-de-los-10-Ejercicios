from formaGeometrica import formaGeometrica

class Rectangulo(formaGeometrica):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.__base = base
        self.__altura = altura

    def get_base(self):
        return self.__base
    def set_base(self, base):
        self.__base = base

    def get_altura(self):
        return self.__altura
    def set_altura(self, altura):
        self.__altura = altura

    def calcularArea(self):
        return self.__base * self.__altura