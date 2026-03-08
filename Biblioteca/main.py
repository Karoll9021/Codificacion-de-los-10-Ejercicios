from Usuario import Usuario
from Libro import Libro
from Estudiante import Estudiante
from Profesor import Profesor

# Crear 5 objetos Libro

libro1 = Libro("978-0-06-112008-4", "Cien años de soledad",       "Gabriel García Márquez", "Realismo mágico")
libro2 = Libro("978-84-376-0494-7", "Don Quijote de la Mancha",   "Miguel de Cervantes",    "Novela clásica")
libro3 = Libro("978-0-14-028329-7", "El amor en los tiempos del cólera", "Gabriel García Márquez", "Romance")
libro4 = Libro("978-84-08-04928-8", "La sombra del viento",       "Carlos Ruiz Zafón",      "Misterio")
libro5 = Libro("978-0-7432-7356-5", "El principito",              "Antoine de Saint-Exupéry","Fábula")

# Array con todos los libros instanciados

catalogo_libros = [libro1, libro2, libro3, libro4, libro5]

# Volver popular un libro

libro1.set_popular(True)   # "Cien años de soledad" es el libro popular

# Crear 6 objetos Estudiante

estudiante1 = Estudiante("E001", "Juan",    "Pérez",    "juan@uni.edu",    "Ingeniería Informática")
estudiante2 = Estudiante("E002", "María",   "Gómez",    "maria@uni.edu",   "Ciencias Sociales")
estudiante3 = Estudiante("E003", "Carlos",  "López",    "carlos@uni.edu",  "Arquitectura")
estudiante4 = Estudiante("E004", "Ana",     "Martínez", "ana@uni.edu",     "Medicina")
estudiante5 = Estudiante("E005", "Luis",    "Rodríguez","luis@uni.edu",    "Derecho")
estudiante6 = Estudiante("E006", "Sofía",   "Hernández","sofia@uni.edu",   "Psicología")

# Crear 6 objetos Profesor

profesor1 = Profesor("P001", "Dr. Smith",   "Johnson", "smith@uni.edu",   "Física")
profesor2 = Profesor("P002", "Dr. Brown",   "Davis",   "brown@uni.edu",   "Química")
profesor3 = Profesor("P003", "Dr. Wilson",  "Miller",  "wilson@uni.edu",  "Biología")
profesor4 = Profesor("P004", "Dra. García", "Ruiz",    "garcia@uni.edu",  "Matemáticas")
profesor5 = Profesor("P005", "Dr. Torres",  "Sánchez", "torres@uni.edu",  "Historia")
profesor6 = Profesor("P006", "Dra. Flores", "Reyes",   "flores@uni.edu",  "Literatura")

# Asignar al menos 3 libros a cada usuario

# Estudiantes (límite: 3 libros)
estudiante1.prestar_libro(libro1)
estudiante1.prestar_libro(libro2)
estudiante1.prestar_libro(libro3)

estudiante2.prestar_libro(libro2)
estudiante2.prestar_libro(libro4)
estudiante2.prestar_libro(libro5)

estudiante3.prestar_libro(libro1)
estudiante3.prestar_libro(libro3)
estudiante3.prestar_libro(libro5)

estudiante4.prestar_libro(libro2)
estudiante4.prestar_libro(libro3)
estudiante4.prestar_libro(libro4)

estudiante5.prestar_libro(libro1)
estudiante5.prestar_libro(libro4)
estudiante5.prestar_libro(libro5)

estudiante6.prestar_libro(libro1)
estudiante6.prestar_libro(libro2)
estudiante6.prestar_libro(libro5)

# Profesores (límite: 5 libros)
profesor1.prestar_libro(libro1)
profesor1.prestar_libro(libro2)
profesor1.prestar_libro(libro3)
profesor1.prestar_libro(libro4)

profesor2.prestar_libro(libro2)
profesor2.prestar_libro(libro3)
profesor2.prestar_libro(libro5)

profesor3.prestar_libro(libro1)
profesor3.prestar_libro(libro4)
profesor3.prestar_libro(libro5)

profesor4.prestar_libro(libro1)
profesor4.prestar_libro(libro2)
profesor4.prestar_libro(libro3)
profesor4.prestar_libro(libro4)
profesor4.prestar_libro(libro5)

profesor5.prestar_libro(libro3)
profesor5.prestar_libro(libro4)
profesor5.prestar_libro(libro5)

profesor6.prestar_libro(libro1)
profesor6.prestar_libro(libro2)
profesor6.prestar_libro(libro4)

# Mostrar catálogo de libros

print("=" * 55)
print("          CATÁLOGO DE LIBROS DISPONIBLES")
print("=" * 55)
for libro in catalogo_libros:
    print(f"  {libro}")

# Mostrar total de estudiantes con sus libros

estudiantes = [estudiante1, estudiante2, estudiante3,
               estudiante4, estudiante5, estudiante6]

print("\n" + "=" * 55)
print(f"   ESTUDIANTES REGISTRADOS (Total: {len(estudiantes)})")
print("=" * 55)
for est in estudiantes:
    print(est)
    print()


# Mostrar total de profesores con sus libros

profesores = [profesor1, profesor2, profesor3,
              profesor4, profesor5, profesor6]

print("=" * 55)
print(f"   PROFESORES REGISTRADOS (Total: {len(profesores)})")
print("=" * 55)
for prof in profesores:
    print(prof)
    print()
