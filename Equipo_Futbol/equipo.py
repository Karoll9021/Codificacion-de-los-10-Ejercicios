class equipo():
    def __init__(self, nombre, ciudad, entrenador):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__entrenador = entrenador
        self.__jugadores = []

    def get_nombre(self):
        return self.__nombre
    
    def get_cuidad(self):
        return self.__ciudad
    
    def get_entrenador(self):
        return self.__entrenador
    
    def get_jugadores(self):
        return self.__jugadores
    
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_cuidad(self, cuidad):
        self.__ciudad = cuidad

    def set_entrenador(self, entrenador):
        self.__entrenador = entrenador

    def agregarJugadores(self, jugador):
        self.__jugadores.append(jugador)
        print(f"{jugador.get_nombre()} fue agregado al equipo {self.__nombre}.")
    
    def removerJugadores(self, jugador):
        self.__jugadores.remove(jugador)
        print(f"{jugador.get_nombre()} fue removido del equipo {self.__nombre}.")

    def mostrarPlantilla(self):
        print(f"\nEquipo: {self.__nombre} | Ciudad: {self.__ciudad} | Entrenador: {self.__entrenador}")
        for j in self.__jugadores:
            print(f"  {j}")

    def __str__(self):
        return f"Equipo: {self.__nombre} | Ciudad: {self.__ciudad} | Entrenador: {self.__entrenador} | Jugadores: {len(self.__jugadores)}"