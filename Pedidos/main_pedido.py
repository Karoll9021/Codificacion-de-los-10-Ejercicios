from Cliente import Cliente
from producto import Producto
from pedido import Pedido

# Primero los clientes
c1 = Cliente("Ana Perez", "ana@email.com", "3001112233")
c2 = Cliente("Juan Torres", "juan@email.com", "3004445566")
c3 = Cliente("Maria Lopez", "maria@email.com", "3007778899")
c4 = Cliente("Carlos Ruiz", "carlos@email.com", "3009990011")

print("=== CLIENTES ===")
print(c1)
print(c2)
print(c3)
print(c4)

# Luego los productos
p1 = Producto("P001", "Laptop", 3500000)
p2 = Producto("P002", "Mouse", 80000)
p3 = Producto("P003", "Teclado", 150000)
p4 = Producto("P004", "Monitor", 1200000)

print("\n=== PRODUCTOS ===")
print(p1)
print(p2)
print(p3)
print(p4)

# Por ultimo los pedidos (necesitan cliente y productos)
print("\n=== PEDIDOS ===")
ped1 = Pedido(c1, "2024-03-01")
ped1.agregarProducto(p1)
ped1.agregarProducto(p2)

ped2 = Pedido(c2, "2024-03-02")
ped2.agregarProducto(p3)

ped3 = Pedido(c3, "2024-03-03")
ped3.agregarProducto(p4)

ped4 = Pedido(c4, "2024-03-04")
ped4.agregarProducto(p1)
ped4.agregarProducto(p3)

print("\n=== RESUMEN ===")
print(ped1)
print(ped2)
print(ped3)
print(ped4)
