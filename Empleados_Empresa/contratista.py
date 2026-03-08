from empleado import Empleado

class Contratista(Empleado):
    def __init__(self, id, salario, nombre, tarifaHora, horasTrabajadas):
        super().__init__(id, salario, nombre)
        self.__tarifaHora = tarifaHora
        self.__horasTrabajadas = horasTrabajadas

    def get_tarifaHora(self):
        return self.__tarifaHora

    def set_tarifaHora(self, tarifaHora):
        self.__tarifaHora = tarifaHora

    def get_horasTrabajadas(self):
        return self.__horasTrabajadas

    def set_horasTrabajadas(self, horasTrabajadas):
        self.__horasTrabajadas = horasTrabajadas

    def calcularSalario(self):
        return self.__tarifaHora * self.__horasTrabajadas

    def __str__(self):
        return f"Contratista: {self.get_nombre()} | ID: {self.get_id()} | Tarifa: {self.__tarifaHora} | Horas: {self.__horasTrabajadas} | Total: {self.calcularSalario()}"
