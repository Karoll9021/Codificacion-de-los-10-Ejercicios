class jaula():
    def __init__(self, numero, capacidad, cuidador):
        self.__numero = numero
        self.__capacidad = capacidad
        self.__cuidador = cuidador
        self.__animales = []

    def get_numero(self):
        return self.__numero
    
    def get_capacidad(self):
        return self.__capacidad
    
    def get_cuidador(self):
        return self.__cuidador
    
    def set_numero(self, numero):
        self.__numero = numero

    def set_capacidad(self, capacidad):
        self.__capacidad = capacidad

    def set_cuidador(self, cuidador):
        self.__cuidador = cuidador

    def get_animales(self):
        return self.__animales
    
    def agregarAnimal(self, animal):
        self.__animales.append(animal)
        print(f"{animal.get_nombre()} fue agregado a la jaula #{self.__numero}.")

    def mostrarAnimales(self):
        print(f"\nJaula #{self.__numero} | Cuidador: {self.__cuidador.get_nombre()}")
        for a in self.__animales:
            print(f"  {a}")

    def __str__(self):
        return f"Jaula #{self.__numero} | Capacidad: {self.__capacidad} | Cuidador: {self.__cuidador.get_nombre()} | Animales: {len(self.__animales)}"
