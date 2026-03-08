from circulo import Circulo
from rectangulo import Rectangulo

c1 = Circulo("Rojo", 5)
c2 = Circulo("Azul", 3)
r1 = Rectangulo("Verde", 4, 6)
r2 = Rectangulo("Amarillo", 10, 2)

print("=== FORMAS GEOMETRICAS ===")
c1.mostrarInformacion()
c2.mostrarInformacion()
r1.mostrarInformacion()
r2.mostrarInformacion()

print("\n=== Calcular Area ===")
formas = [c1, c2, r1, r2]
for f in formas:
    print(f"{type(f).__name__} color {f.get_color()} -> Area: {f.calcularArea()}")