class automovil():
    def __init__(self, marca, modelo, anio, color, motor):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__color = color
        self.__motor = motor

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_color(self):
        return self.__color

    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_anio(self, anio):
        self.__anio = anio

    def set_color(self, color):
        self.__color = color

    def encender(self):
        print(f"El {self.__marca} {self.__modelo} se ha encendido.")

    def apagar(self):
        print(f"El {self.__marca} {self.__modelo} se ha apagado.")

    def acelerar(self, velocidad):
        print(f"El {self.__marca} {self.__modelo} esta acelerando a {velocidad} km/h.")

    def __str__(self):
        return f"Automovil: {self.__marca} {self.__modelo} {self.__anio} | Color: {self.__color} | {self.__motor}"
