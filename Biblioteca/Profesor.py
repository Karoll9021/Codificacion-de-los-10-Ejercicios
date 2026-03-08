from Usuario import Usuario

class Profesor(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, departamento):
        super().__init__(identificacion, nombre, apellido, correo)
        self.__departamento = departamento
        self.__limite_libros = 5

    def prestar_libro(self, libro):
        if len(self.get_libros_prestados()) < self.__limite_libros:
            self.agregar_libro_prestado(libro)
            return f"{self.get_nombre()} ha prestado el libro: {libro}"
        else:
            return f"{self.get_nombre()} ha alcanzado el límite de {self.__limite_libros} libros prestados."

    # Getters
    def get_departamento(self):
        return self.__departamento

    def get_limite_libros(self):
        return self.__limite_libros

    # Setters
    def set_departamento(self, nuevo_departamento):
        self.__departamento = nuevo_departamento

    def set_limite_libros(self, nuevo_limite):
        self.__limite_libros = nuevo_limite

    def __str__(self):
        libros = self.get_libros_prestados()
        libros_str = "\n      ".join([f"- {libro}" for libro in libros]) if libros else "Ninguno"
        return (
            f"  Profesor : {self.get_nombre()} {self.get_apellido()}\n"
            f"    ID       : {self.get_identificacion()}\n"
            f"    Correo   : {self.get_correo()}\n"
            f"    Depto.   : {self.__departamento}\n"
            f"    Libros   : {libros_str}"
        )
