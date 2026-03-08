class cuidador:
    def __init__(self, nombre, aniosExperiencia):
        self.__nombre = nombre
        self.__aniosExperiencia = aniosExperiencia

    def get_nombre(self):
        return self.__nombre
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_aniosExperiencia(self):
        return self.__aniosExperiencia
    def set_aniosExperiencia(self, aniosExperiencia):
        self.__aniosExperiencia = aniosExperiencia

    def __str__(self):
        return f"Cuidador: {self.__nombre} | Experiencia: {self.__aniosExperiencia} anios"