from cuenta_bancaria import CuentaBancaria

c1 = CuentaBancaria("001-123", "Ana Lopez", 1500, "2023-01-10")
c2 = CuentaBancaria("001-456", "Pedro Gomez", 3200, "2022-05-20")
c3 = CuentaBancaria("001-789", "Maria Torres", 800, "2024-02-15")
c4 = CuentaBancaria("001-321", "Luis Herrera", 5000, "2021-11-30")

print("=== CUENTAS BANCARIAS ===")
print(c1)
print(c2)
print(c3)
print(c4)

print("\n=== DEPOSITAR DINERO ===")
c1.depositarDinero(500)
c4.depositarDinero(2000)

print("\n=== RETIRAR DINERO ===")
c2.retirarDinero(1000)
c3.retirarDinero(900)

print("\n=== CONSULTAR SALDO ===")
c1.consultarSaldo()
c2.consultarSaldo()
c3.consultarSaldo()
c4.consultarSaldo()
