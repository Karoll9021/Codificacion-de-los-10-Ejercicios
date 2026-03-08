from animal import animal

class aves(animal):
    def __init__(self, nombre, edad, especie, envergaduraAlas):
        super().__init__(nombre, edad, especie)

        self.__envergaduraAlas = envergaduraAlas

    def get_envergaduraAlas(self):
        return self.__envergaduraAlas
    
    def set_envergaduraAlas(self, envergaduraAlas):
        self.__envergaduraAlas = envergaduraAlas

    def hacerSonido(self):
        print(f"{self.get_nombre()} canta")

    def volar(self):
        print(f"{self.get_nombre()} esta volando")

    def __str__(self):
        return super().__str__() + f" | Envergadura: {self.__envergaduraAlas}cm"