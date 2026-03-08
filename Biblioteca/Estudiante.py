from Usuario import Usuario

class Estudiante(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, carrera):
        super().__init__(identificacion, nombre, apellido, correo)
        self.__carrera = carrera
        self.__limite_libros = 3

    def prestar_libro(self, libro):
        if len(self.get_libros_prestados()) < self.__limite_libros:
            self.agregar_libro_prestado(libro)
            return f"{self.get_nombre()} ha prestado el libro: {libro}"
        else:
            return f"{self.get_nombre()} ha alcanzado el límite de {self.__limite_libros} libros prestados."

    # Getters
    def get_carrera(self):
        return self.__carrera

    def get_limite_libros(self):
        return self.__limite_libros

    # Setters
    def set_carrera(self, nueva_carrera):
        self.__carrera = nueva_carrera

    def set_limite_libros(self, nuevo_limite):
        self.__limite_libros = nuevo_limite

    def __str__(self):
        libros = self.get_libros_prestados()
        libros_str = "\n      ".join([f"- {libro}" for libro in libros]) if libros else "Ninguno"
        return (
            f"  Estudiante: {self.get_nombre()} {self.get_apellido()}\n"
            f"    ID       : {self.get_identificacion()}\n"
            f"    Correo   : {self.get_correo()}\n"
            f"    Carrera  : {self.__carrera}\n"
            f"    Libros   : {libros_str}"
        )
