from jugador import jugador
from equipo import equipo

# Primero los jugadores (existen independiente del equipo)
j1 = jugador("Carlos Ruiz", 25, "Delantero", 9)
j2 = jugador("Luis Perez", 28, "Portero", 1)
j3 = jugador("Mario Diaz", 22, "Defensa", 4)
j4 = jugador("Jorge Mora", 26, "Mediocampo", 8)

print("=== JUGADORES ===")
print(j1)
print(j2)
print(j3)
print(j4)

# Luego el equipo
equipo = equipo("Atletico FC", "Medellin", "Ricardo Lopez")

print("\n=== AGREGANDO JUGADORES ===")
equipo.agregarJugadores(j1)
equipo.agregarJugadores(j2)
equipo.agregarJugadores(j3)
equipo.agregarJugadores(j4)

equipo.mostrarPlantilla()

print("\n=== REMOVIENDO JUGADOR ===")
equipo.removerJugadores(j3)

print("\n=== VER PLANTILLA ===")
equipo.mostrarPlantilla()