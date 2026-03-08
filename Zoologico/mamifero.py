from animal import animal

class mamifero(animal):
    def __init__(self, nombre, edad, especie, tipoPelaje):
        super().__init__(nombre, edad, especie)
        
        self.__tipoPelaje = tipoPelaje

    def get_tipoPelaje(self):
        return self._tipoPelaje
    
    def set_tipoPelaje(self, tipoPelaje):
        self._tipoPelaje = tipoPelaje

    def amamantan(self):
        print(f"{self.get_nombre()} amamanta a sus crias.")

    def hacerSonido(self):
        print(f"{self.get_nombre()} ruge.")

    def __str__(self):
        return super().__str__() + f" | Pelaje: {self.__tipoPelaje}"