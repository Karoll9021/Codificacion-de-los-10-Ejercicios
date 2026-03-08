class CuentaBancaria:
    def __init__(self, numeroCuenta, titular, saldo, fecha_apertura):
        self.__numeroCuenta = numeroCuenta
        self.__titular = titular
        self.__saldo = saldo
        self.__fecha_apertura = fecha_apertura

    def get_numeroCuenta(self):
        return self.__numeroCuenta
    def set_numeroCuenta(self, numeroCuenta):
        self.__numeroCuenta = numeroCuenta

    def get_titular(self):
        return self.__titular
    def set_titular(self, titular):
        self.__titular = titular

    def get_saldo(self):
        return self.__saldo
    def set_saldo(self, saldo):
        self.__saldo = saldo

    def get_fecha_apertura(self):
        return self.__fecha_apertura
    def set_fecha_apertura(self, fecha_apertura):
        self.__fecha_apertura = fecha_apertura

    def depositarDinero(self, monto):
        self.__saldo += monto
        print(f"{self.__titular} deposito {monto}. Nuevo saldo: {self.__saldo}")

    def retirarDinero(self, monto):
        if monto > self.__saldo:
            print(f"{self.__titular} intento retirar {monto} pero tiene saldo insuficiente.")
        else:
            self.__saldo -= monto
            print(f"{self.__titular} retiro {monto}. Nuevo saldo: {self.__saldo}")

    def consultarSaldo(self):
        print(f"Saldo actual de {self.__titular}: {self.__saldo}")

    def __str__(self):
        return f"Cuenta: {self.__numeroCuenta} | Titular: {self.__titular} | Saldo: {self.__saldo} | Apertura: {self.__fecha_apertura}"
