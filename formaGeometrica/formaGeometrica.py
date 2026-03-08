class formaGeometrica:
    def __init__(self, color):
        self.__color = color

    def get_color(self):
        return self.__color
    def set_color(self, color):
        self.__color = color

    def calcularArea(self):
        return 0

    def mostrarInformacion(self):
        print(f"Forma: {type(self).__name__} | Color: {self.__color} | Area: {self.calcularArea()}")