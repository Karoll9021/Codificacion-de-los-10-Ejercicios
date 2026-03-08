from empleado import Empleado
from empleado_fijo import EmpleadoFijo
from contratista import Contratista

# --- Empleados base ---
print("=== EMPLEADOS ===")
emp1 = Empleado(1, 2500, "Laura Gomez")
emp2 = Empleado(2, 3100, "Carlos Ruiz")
emp3 = Empleado(3, 2800, "Sofia Martinez")
emp4 = Empleado(4, 3400, "Andres Torres")

print(emp1)
print(emp2)
print(emp3)
print(emp4)

# --- Empleados fijos ---
print("\n=== EMPLEADOS FIJOS ===")
ef1 = EmpleadoFijo(101, 0, "Mariana Lopez", 4500)
ef2 = EmpleadoFijo(102, 0, "Diego Herrera", 3800)
ef3 = EmpleadoFijo(103, 0, "Valentina Cruz", 5200)
ef4 = EmpleadoFijo(104, 0, "Sebastian Mora", 4100)

print(ef1)
print(ef2)
print(ef3)
print(ef4)

# --- Contratistas ---
print("\n=== CONTRATISTAS ===")
con1 = Contratista(201, 0, "Felipe Vargas", 25, 160)
con2 = Contratista(202, 0, "Natalia Rios", 30, 140)
con3 = Contratista(203, 0, "Julian Pena", 20, 180)
con4 = Contratista(204, 0, "Camila Jimenez", 35, 120)

print(con1)
print(con2)
print(con3)
print(con4)

# --- Polimorfismo ---
print("\n=== CALCULO DE SALARIOS (Polimorfismo) ===")
todos = [emp1, emp2, emp3, emp4, ef1, ef2, ef3, ef4, con1, con2, con3, con4]
for persona in todos:
    print(f"{persona.get_nombre()} -> Salario: {persona.calcularSalario()}")
