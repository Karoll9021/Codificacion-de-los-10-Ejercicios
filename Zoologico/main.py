from aves import aves
from mamifero import mamifero
from jaula import jaula
from cuidador import cuidador

cui1 = cuidador("Roberto Sanz", 10)
cui2 = cuidador("Elena Mora", 5)
cui3 = cuidador("Pedro Diaz", 8)
cui4 = cuidador("Laura Gomez", 3)

print("=== CUIDADORES ===")
print(cui1)
print(cui2)
print(cui3)
print(cui4)

# Luego los mamiferos
m1 = mamifero("Leon", 5, "Panthera leo", "Corto")
m2 = mamifero("Tigre", 3, "Panthera tigris", "Rayado")
m3 = mamifero("Oso", 7, "Ursus arctos", "Largo")
m4 = mamifero("Lobo", 4, "Canis lupus", "Gris")

print("\n=== MAMIFEROS ===")
print(m1)
print(m2)
print(m3)
print(m4)

# Luego las aves
a1 = aves("Aguila", 4, "Aquila chrysaetos", 200)
a2 = aves("Loro", 2, "Amazona amazonica", 50)
a3 = aves("Tucan", 3, "Ramphastos toco", 80)
a4 = aves("Flamingo", 6, "Phoenicopterus", 120)

print("\n=== AVES ===")
print(a1)
print(a2)
print(a3)
print(a4)

# Por ultimo las jaulas
j1 = jaula(1, 5, cui1)
j2 = jaula(2, 4, cui2)
j3 = jaula(3, 3, cui3)
j4 = jaula(4, 6, cui4)

print("\n=== AGREGANDO ANIMALES ===")
j1.agregarAnimal(m1)
j1.agregarAnimal(m2)
j2.agregarAnimal(m3)
j2.agregarAnimal(m4)
j3.agregarAnimal(a1)
j3.agregarAnimal(a2)
j4.agregarAnimal(a3)
j4.agregarAnimal(a4)

print("\n=== JAULAS ===")
j1.mostrarAnimales()
j2.mostrarAnimales()
j3.mostrarAnimales()
j4.mostrarAnimales()

print("\n=== METODOS PROPIOS ===")
m1.amamantan()
m2.amamantan()
m3.amamantan()
m4.amamantan()
a1.volar()
a2.volar()
a3.volar()
a4.volar()

print("\n=== POLIMORFISMO - hacerSonido() ===")
for animal in [m1, m2, m3, m4, a1, a2, a3, a4]:
    animal.hacerSonido()