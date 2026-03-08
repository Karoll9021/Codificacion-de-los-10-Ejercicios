class Estudiante:
    def __init__(self, nombre, codigoEstudiantil, carrera):
        self.__nombre = nombre
        self.__codigoEstudiantil = codigoEstudiantil
        self.__carrera = carrera
        self.__cursos = []

    def get_nombre(self):
        return self.__nombre
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_codigoEstudiantil(self):
        return self.__codigoEstudiantil
    def set_codigoEstudiantil(self, codigoEstudiantil):
        self.__codigoEstudiantil = codigoEstudiantil

    def get_carrera(self):
        return self.__carrera
    def set_carrera(self, carrera):
        self.__carrera = carrera

    def get_cursos(self):
        return self.__cursos

    def matricular(self, curso):
        self.__cursos.append(curso)
        print(f"{self.__nombre} se matriculo en el curso {curso.get_nombre()}.")

    def retirar(self, curso):
        self.__cursos.remove(curso)
        print(f"{self.__nombre} se retiro del curso {curso.get_nombre()}.")

    def __str__(self):
        return f"Estudiante: {self.__nombre} | Codigo: {self.__codigoEstudiantil} | Carrera: {self.__carrera} | Cursos: {len(self.__cursos)}"
