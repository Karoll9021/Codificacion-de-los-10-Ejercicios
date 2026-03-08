class Usuario:
    def __init__(self, identificacion, nombre, apellido, correo):
        self.__identificacion = identificacion
        self.__nombre = nombre
        self.__apellido = apellido
        self.__correo = correo
        self.__libros_prestados = []

    # Getters
    def get_identificacion(self):
        return self.__identificacion

    def get_nombre(self):
        return self.__nombre

    def get_apellido(self):
        return self.__apellido

    def get_correo(self):
        return self.__correo

    def get_libros_prestados(self):
        return self.__libros_prestados

    # Setters
    def set_identificacion(self, identificacion):
        self.__identificacion = identificacion

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_apellido(self, apellido):
        self.__apellido = apellido

    def set_correo(self, correo):
        self.__correo = correo

    def agregar_libro_prestado(self, libro):
        self.__libros_prestados.append(libro)
