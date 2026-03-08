from motor import motor
from automovil import automovil

m1 = motor(1600, "Gasolina", 120)
m2 = motor(2000, "Diesel", 150)
m3 = motor(1400, "Hibrido", 100)
m4 = motor(3000, "Gasolina", 200)

auto1 = automovil("Toyota", "Corolla", 2022, "Blanco", m1)
auto2 = automovil("Mazda", "CX5", 2023, "Rojo", m2)
auto3 = automovil("Honda", "Fit", 2021, "Azul", m3)
auto4 = automovil("Ford", "Mustang", 2020, "Negro", m4)

print("=== AUTOMOVILES ===")
print(auto1)
print(auto2)
print(auto3)
print(auto4)

catalogo_automovil = [auto1, auto2, auto3, auto4]

print("=== OPERACIONES ===")
auto1.encender()
auto1.acelerar(60)
auto1.apagar()

auto2.encender()
auto2.acelerar(80)
auto2.apagar()

auto3.encender()
auto3.acelerar(100)
auto3.apagar()

auto4.encender()
auto4.acelerar(120)
auto4.apagar()