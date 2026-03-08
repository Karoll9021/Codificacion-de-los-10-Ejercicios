class animal():
    def __init__(self, nombre, edad, especie):
        self.__nombre = nombre
        self.__edad = edad
        self.__especie = especie

    def get_nombre(self):
        return self.__nombre
    
    def get_edad(self):
        return self.__edad
    
    def get_especie(self):
        return self.__especie
    
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_especie(self, especie):
        self.__especie = especie

    def hacerSonido(self):
        print(f"{self.__nombre} hace un sonido.")

    def comer(self):
        print(f"{self.__nombre} esta comiendo.")

    def __str__(self):
        return f"{type(self).__name__}: {self.__nombre} | Especie: {self.__especie} | Edad: {self.__edad}"