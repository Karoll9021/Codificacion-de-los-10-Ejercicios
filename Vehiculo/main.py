from Terrestres import Terrestres
from Barcos import Barcos

t1 = Terrestres("Toyota", "Bus", 40, 4)
t2 = Terrestres("Ford", "Camion", 2, 6)
b1 = Barcos("Carnival", "Crucero", 3000, "Motor Diesel")
b2 = Barcos("Yamaha", "Lancha", 8, "Motor Gasolina")

print("=== VEHICULOS ===")
print(t1)
print(t2)
print(b1)
print(b2)

print("\n=== METODOS PROPIOS ===")
t1.frenar()
t2.frenar()
b1.anclar()
b2.anclar()

print("\n=== MOVER ===")
for v in [t1, t2, b1, b2]:
    v.mover()