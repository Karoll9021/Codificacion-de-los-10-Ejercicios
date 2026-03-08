# Actividad POO en Python

Implementacion de diagramas de clases UML en Python aplicando los conceptos de Programacion Orientada a Objetos.

## Integrantes
- Estudiante

## Tecnologia
- Python 3.x

## Como ejecutar cada ejercicio
Entrar a la carpeta del ejercicio y correr: `python main.py`

---

## Estructura del proyecto

```
POO-Python/
├── Automovil/
├── Biblioteca/
├── Cuenta_Bancaria/
├── Empleados_Empresa/
├── Equipo_Futbol/
├── formaGeometrica/
├── Pedidos/
├── Universidad/
├── Vehiculo/
└── Zoologico/
```

---

## Ejercicio 1 - Cuenta Bancaria
**Carpeta:** `Cuenta_Bancaria/`

**Clases:** `CuentaBancaria`

**Descripcion:** Clase que representa una cuenta bancaria con sus operaciones basicas.

**Atributos:** numeroCuenta, titular, saldo, fecha_apertura

**Metodos:** depositarDinero(monto), retirarDinero(monto), consultarSaldo()

**Conceptos:** Encapsulamiento, getters y setters

---

## Ejercicio 2 - Automovil y Motor
**Carpeta:** `Automovil/`

**Clases:** `Motor`, `Automovil`

**Descripcion:** Un automovil esta compuesto por un motor. Se crean primero los motores y luego los autos.

**Atributos Motor:** cilindrada, tipoCombustible, potencia

**Atributos Automovil:** marca, modelo, anio, color, motor

**Metodos Automovil:** encender(), apagar(), acelerar(velocidad)

**Conceptos:** Encapsulamiento, Composicion (Automovil TIENE un Motor)

---

## Ejercicio 3 - Empleados de Empresa
**Carpeta:** `Empleados_Empresa/`

**Clases:** `Empleado`, `EmpleadoFijo`, `Contratista`

**Descripcion:** Sistema de empleados donde EmpleadoFijo y Contratista heredan de Empleado. Cada tipo calcula su salario de forma diferente.

**Metodos:** calcularSalario()
- Empleado: retorna salario base
- EmpleadoFijo: retorna salarioFijo
- Contratista: retorna tarifaHora x horasTrabajadas

**Conceptos:** Encapsulamiento, Herencia, Polimorfismo

---

## Ejercicio 4 - Equipo de Futbol
**Carpeta:** `Equipo_Futbol/`

**Clases:** `Jugador`, `Equipo`

**Descripcion:** Un equipo de futbol tiene jugadores. Los jugadores existen independientemente del equipo.

**Atributos Jugador:** nombre, edad, posicion, numeroCamiseta

**Atributos Equipo:** nombre, ciudad, entrenador, jugadores

**Metodos Equipo:** agregarJugadores(jugador), removerJugadores(jugador), mostrarPlantilla()

**Conceptos:** Encapsulamiento, Agregacion (Equipo TIENE Jugadores)

---

## Ejercicio 5 - Formas Geometricas
**Carpeta:** `formaGeometrica/`

**Clases:** `FormaGeometrica`, `Circulo`, `Rectangulo`

**Descripcion:** Circulo y Rectangulo heredan de FormaGeometrica y cada una calcula su area de forma diferente.

**Metodos:**
- Circulo: calcularArea() = pi x radio²
- Rectangulo: calcularArea() = base x altura

**Conceptos:** Encapsulamiento, Herencia, Polimorfismo

---

## Ejercicio 6 - Vehiculos
**Carpeta:** `Vehiculo/`

**Clases:** `Vehiculo`, `Terrestres`, `Barcos`

**Descripcion:** Terrestres y Barcos heredan de Vehiculo. Cada uno se mueve de forma diferente.

**Metodos:**
- Vehiculo: mover()
- Terrestres: frenar()
- Barcos: anclar()

**Conceptos:** Encapsulamiento, Herencia, Polimorfismo

---

## Ejercicio 7 - Pedidos
**Carpeta:** `Pedidos/`

**Clases:** `Cliente`, `Producto`, `Pedido`

**Descripcion:** Un pedido esta compuesto por un cliente y una lista de productos. Se crean primero los clientes y productos, luego el pedido.

**Metodos Pedido:** agregarProducto(producto), calcula el total automaticamente

**Conceptos:** Encapsulamiento, Composicion (Pedido TIENE Cliente y Productos)

---

## Ejercicio 8 - Zoologico
**Carpeta:** `Zoologico/`

**Clases:** `Cuidador`, `Animal`, `Mamifero`, `Aves`, `Jaula`

**Descripcion:** Mamifero y Aves heredan de Animal. Una Jaula tiene un cuidador y una lista de animales.

**Metodos Animal:** hacerSonido(), comer()
- Mamifero: hacerSonido() -> ruge, amamantan()
- Aves: hacerSonido() -> canta, volar()

**Metodos Jaula:** agregarAnimal(animal), mostrarAnimales()

**Conceptos:** Encapsulamiento, Herencia, Polimorfismo, Agregacion

---

## Ejercicio 9 - Universidad
**Carpeta:** `Universidad/`

**Clases:** `Estudiante`, `Curso`

**Descripcion:** Un estudiante puede matricularse en varios cursos y un curso puede tener varios estudiantes.

**Metodos Estudiante:** matricular(curso), retirar(curso)

**Metodos Curso:** agregarEstudiante(estudiante), removerEstudiante(estudiante)

**Conceptos:** Encapsulamiento, Agregacion bidireccional

---

## Ejercicio 10 - Biblioteca
**Carpeta:** `Biblioteca/`

**Descripcion:** Sistema de biblioteca con usuarios, libros, estudiantes y profesores.

**Conceptos:** Encapsulamiento, Herencia, Polimorfismo

---

## Conceptos de POO aplicados

| Concepto | Descripcion | Ejemplo en el proyecto |
|---|---|---|
| Encapsulamiento | Atributos privados con __ y acceso por getters/setters | Todas las clases |
| Herencia | Una clase hija reutiliza atributos y metodos de la clase padre | Empleado -> EmpleadoFijo |
| Polimorfismo | El mismo metodo se comporta diferente en cada subclase | calcularSalario(), mover(), hacerSonido() |
| Composicion | Una clase CONTIENE otra y depende de ella | Automovil TIENE Motor |
| Agregacion | Una clase TIENE una lista de objetos que existen independiente | Equipo TIENE Jugadores |
