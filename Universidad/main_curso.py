from estudiante import Estudiante
from curso import Curso

# Primero los estudiantes
e1 = Estudiante("Ana Lopez", 1001, "Ingenieria de Sistemas")
e2 = Estudiante("Carlos Ruiz", 1002, "Ingenieria Industrial")
e3 = Estudiante("Maria Torres", 1003, "Administracion")
e4 = Estudiante("Pedro Gomez", 1004, "Contaduria")

print("=== ESTUDIANTES ===")
print(e1)
print(e2)
print(e3)
print(e4)

# Luego los cursos
c1 = Curso("Programacion", "C001", 3)
c2 = Curso("Matematicas", "C002", 4)
c3 = Curso("Base de Datos", "C003", 3)
c4 = Curso("Redes", "C004", 2)

print("\n=== CURSOS ===")
print(c1)
print(c2)
print(c3)
print(c4)

# Agregar estudiantes a cursos
print("\n=== AGREGANDO ESTUDIANTES A CURSOS ===")
c1.agregarEstudiante(e1)
c1.agregarEstudiante(e2)
c2.agregarEstudiante(e2)
c2.agregarEstudiante(e3)
c3.agregarEstudiante(e3)
c3.agregarEstudiante(e4)
c4.agregarEstudiante(e4)
c4.agregarEstudiante(e1)

# Matricular estudiantes en cursos
print("\n=== MATRICULANDO ESTUDIANTES ===")
e1.matricular(c1)
e2.matricular(c2)
e3.matricular(c3)
e4.matricular(c4)

# Retirar un estudiante
print("\n=== RETIRANDO ESTUDIANTE ===")
c1.removerEstudiante(e2)
# e2.retirar(c1)

print("\n=== ESTADO FINAL ===")
print(c1)
print(c2)
print(c3)
print(c4)
