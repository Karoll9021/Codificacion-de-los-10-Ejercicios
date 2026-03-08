class jugador():
    def __init__(self, nombre, edad, posicion, dorsal):
        self.__nombre = nombre
        self.__edad = edad
        self.__posicion = posicion
        self.__dorsal = dorsal

    def get_nombre(self):
        return self.__nombre
    
    def get_edad(self):
        return self.__edad
    
    def get_posicion(self):
        return self.__posicion
    
    def get_dorsal(self):
        return self.__dorsal

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_posicion(self, posicion):
        self.__posicion = posicion

    def set_dorsal(self, dorsal):
        self.__dorsal = dorsal

    def __str__(self):
        return f"Jugador: {self.__nombre} {self.__edad} {self.__posicion} {self.__dorsal}"