class Curso:
    def __init__(self, nombre, codigoCurso, numCreditos):
        self.__nombre = nombre
        self.__codigoCurso = codigoCurso
        self.__numCreditos = numCreditos
        self.__estudiantes = []

    def get_nombre(self):
        return self.__nombre
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_codigoCurso(self):
        return self.__codigoCurso
    def set_codigoCurso(self, codigoCurso):
        self.__codigoCurso = codigoCurso

    def get_numCreditos(self):
        return self.__numCreditos
    def set_numCreditos(self, numCreditos):
        self.__numCreditos = numCreditos

    def get_estudiantes(self):
        return self.__estudiantes

    def agregarEstudiante(self, estudiante):
        self.__estudiantes.append(estudiante)
        print(f"{estudiante.get_nombre()} fue agregado al curso {self.__nombre}.")

    def removerEstudiante(self, estudiante):
        self.__estudiantes.remove(estudiante)
        print(f"{estudiante.get_nombre()} fue removido del curso {self.__nombre}.")

    def __str__(self):
        return f"Curso: {self.__nombre} | Codigo: {self.__codigoCurso} | Creditos: {self.__numCreditos} | Estudiantes: {len(self.__estudiantes)}"
