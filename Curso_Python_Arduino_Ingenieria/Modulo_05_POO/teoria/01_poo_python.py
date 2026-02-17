"""
================================================================================
MÓDULO 5: PROGRAMACIÓN ORIENTADA A OBJETOS
Lección 1: Clases, Objetos, Herencia y Polimorfismo
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Comprender los conceptos de POO
- Crear clases y objetos
- Implementar herencia y polimorfismo
- Usar métodos especiales (dunder methods)
- Aplicar POO a problemas de ingeniería

================================================================================
"""

# ============================================================================
# 5.1 INTRODUCCIÓN A POO
# ============================================================================
"""
La Programación Orientada a Objetos (POO) es un paradigma que organiza
el código en torno a "objetos" que combinan datos y comportamiento.

CONCEPTOS FUNDAMENTALES:
- Clase: Plantilla o molde para crear objetos
- Objeto: Instancia de una clase
- Atributos: Características/datos del objeto
- Métodos: Comportamiento/funciones del objeto

PILARES DE LA POO:
1. Encapsulamiento: Ocultar detalles internos
2. Herencia: Crear clases basadas en otras
3. Polimorfismo: Mismo método, diferente comportamiento
4. Abstracción: Simplificar la complejidad
"""

# ============================================================================
# 5.2 CREACIÓN DE CLASES Y OBJETOS
# ============================================================================

class Estudiante:
    """Clase que representa a un estudiante universitario."""

    # Atributo de clase (compartido por todas las instancias)
    institucion = "Universidad Tecnológica"

    def __init__(self, nombre, matricula, carrera):
        """Constructor: inicializa los atributos del objeto."""
        # Atributos de instancia (únicos para cada objeto)
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        """Agrega una calificación a la lista."""
        if 0 <= calificacion <= 10:
            self.calificaciones.append(calificacion)
        else:
            print("Calificación inválida (debe ser 0-10)")

    def obtener_promedio(self):
        """Calcula y retorna el promedio de calificaciones."""
        if self.calificaciones:
            return sum(self.calificaciones) / len(self.calificaciones)
        return 0

    def mostrar_info(self):
        """Muestra la información del estudiante."""
        print(f"\n--- Información del Estudiante ---")
        print(f"Nombre: {self.nombre}")
        print(f"Matrícula: {self.matricula}")
        print(f"Carrera: {self.carrera}")
        print(f"Institución: {self.institucion}")
        print(f"Promedio: {self.obtener_promedio():.2f}")


# Crear objetos (instancias)
print("="*50)
print("CLASES Y OBJETOS")
print("="*50)

estudiante1 = Estudiante("Ana García", "A001", "Ingeniería en Sistemas")
estudiante2 = Estudiante("Carlos López", "A002", "Ingeniería Civil")

# Usar métodos
estudiante1.agregar_calificacion(9.5)
estudiante1.agregar_calificacion(8.0)
estudiante1.agregar_calificacion(9.0)

estudiante1.mostrar_info()
estudiante2.mostrar_info()

# Acceder a atributos directamente
print(f"\nNombre del estudiante 1: {estudiante1.nombre}")
print(f"Institución: {Estudiante.institucion}")

# ============================================================================
# 5.3 ENCAPSULAMIENTO
# ============================================================================
"""
El encapsulamiento protege los datos internos de una clase.
Python usa convenciones de nomenclatura:
- _atributo: Protegido (convención, accesible pero "privado")
- __atributo: Privado (name mangling)
"""

class CuentaBancaria:
    """Ejemplo de encapsulamiento."""

    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial  # Atributo privado

    def depositar(self, cantidad):
        """Método público para depositar."""
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito de ${cantidad}. Nuevo saldo: ${self.__saldo}")
        else:
            print("Cantidad inválida")

    def retirar(self, cantidad):
        """Método público para retirar."""
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro de ${cantidad}. Nuevo saldo: ${self.__saldo}")
        else:
            print("Fondos insuficientes o cantidad inválida")

    def consultar_saldo(self):
        """Método público para consultar saldo."""
        return self.__saldo

    # Property: forma elegante de acceder a atributos privados
    @property
    def saldo(self):
        """Getter para el saldo."""
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        """Setter para el saldo con validación."""
        if valor >= 0:
            self.__saldo = valor
        else:
            print("El saldo no puede ser negativo")


print("\n" + "="*50)
print("ENCAPSULAMIENTO")
print("="*50)

cuenta = CuentaBancaria("Juan Pérez", 1000)
cuenta.depositar(500)
cuenta.retirar(200)
print(f"Saldo actual: ${cuenta.saldo}")

# ============================================================================
# 5.4 HERENCIA
# ============================================================================
"""
La herencia permite crear clases basadas en otras clases.
La clase hija hereda atributos y métodos de la clase padre.
"""

class Persona:
    """Clase base (padre)."""

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años")


class Empleado(Persona):
    """Clase derivada (hija) de Persona."""

    def __init__(self, nombre, edad, puesto, salario):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, edad)
        self.puesto = puesto
        self.salario = salario

    def presentarse(self):
        """Sobrescribe el método de la clase padre."""
        super().presentarse()
        print(f"Trabajo como {self.puesto}")

    def calcular_salario_anual(self):
        return self.salario * 12


class Ingeniero(Empleado):
    """Herencia multinivel."""

    def __init__(self, nombre, edad, puesto, salario, especialidad):
        super().__init__(nombre, edad, puesto, salario)
        self.especialidad = especialidad

    def presentarse(self):
        super().presentarse()
        print(f"Mi especialidad es {self.especialidad}")


print("\n" + "="*50)
print("HERENCIA")
print("="*50)

persona = Persona("María", 25)
persona.presentarse()

print()
empleado = Empleado("Pedro", 30, "Analista", 25000)
empleado.presentarse()
print(f"Salario anual: ${empleado.calcular_salario_anual():,}")

print()
ingeniero = Ingeniero("Laura", 28, "Ingeniera de Software", 35000, "Backend")
ingeniero.presentarse()

# ============================================================================
# 5.5 POLIMORFISMO
# ============================================================================
"""
Polimorfismo: misma interfaz (método), diferente implementación.
"""

class Figura:
    """Clase base para figuras geométricas."""

    def area(self):
        raise NotImplementedError("Subclases deben implementar area()")

    def perimetro(self):
        raise NotImplementedError("Subclases deben implementar perimetro()")


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        import math
        return math.pi * self.radio ** 2

    def perimetro(self):
        import math
        return 2 * math.pi * self.radio


class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2, lado3):
        self.base = base
        self.altura = altura
        self.lados = [lado1, lado2, lado3]

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return sum(self.lados)


print("\n" + "="*50)
print("POLIMORFISMO")
print("="*50)

# Lista de diferentes figuras
figuras = [
    Rectangulo(5, 3),
    Circulo(4),
    Triangulo(6, 4, 5, 5, 6)
]

# Polimorfismo: mismo método, diferente comportamiento
for fig in figuras:
    nombre = type(fig).__name__
    print(f"\n{nombre}:")
    print(f"  Área: {fig.area():.2f}")
    print(f"  Perímetro: {fig.perimetro():.2f}")

# ============================================================================
# 5.6 MÉTODOS ESPECIALES (DUNDER METHODS)
# ============================================================================

class Vector:
    """Clase que representa un vector 2D."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """Representación legible (para print)."""
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        """Representación técnica."""
        return f"Vector({self.x}, {self.y})"

    def __add__(self, otro):
        """Suma de vectores (v1 + v2)."""
        return Vector(self.x + otro.x, self.y + otro.y)

    def __sub__(self, otro):
        """Resta de vectores (v1 - v2)."""
        return Vector(self.x - otro.x, self.y - otro.y)

    def __mul__(self, escalar):
        """Multiplicación por escalar (v * n)."""
        return Vector(self.x * escalar, self.y * escalar)

    def __eq__(self, otro):
        """Comparación de igualdad (v1 == v2)."""
        return self.x == otro.x and self.y == otro.y

    def __abs__(self):
        """Magnitud del vector (abs(v))."""
        return (self.x**2 + self.y**2) ** 0.5

    def __len__(self):
        """Dimensión del vector."""
        return 2


print("\n" + "="*50)
print("MÉTODOS ESPECIALES")
print("="*50)

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 3 = {v1 * 3}")
print(f"|v1| = {abs(v1)}")
print(f"v1 == v2: {v1 == v2}")

# ============================================================================
# 5.7 MÉTODOS DE CLASE Y ESTÁTICOS
# ============================================================================

class Temperatura:
    """Clase con métodos de clase y estáticos."""

    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9/5 + 32

    @property
    def kelvin(self):
        return self.celsius + 273.15

    @classmethod
    def desde_fahrenheit(cls, fahrenheit):
        """Crea una instancia desde Fahrenheit."""
        celsius = (fahrenheit - 32) * 5/9
        return cls(celsius)

    @classmethod
    def desde_kelvin(cls, kelvin):
        """Crea una instancia desde Kelvin."""
        celsius = kelvin - 273.15
        return cls(celsius)

    @staticmethod
    def es_congelacion(celsius):
        """Verifica si es temperatura de congelación."""
        return celsius <= 0

    def __str__(self):
        return f"{self.celsius:.2f}°C / {self.fahrenheit:.2f}°F / {self.kelvin:.2f}K"


print("\n" + "="*50)
print("MÉTODOS DE CLASE Y ESTÁTICOS")
print("="*50)

# Crear desde Celsius
t1 = Temperatura(25)
print(f"Desde Celsius: {t1}")

# Crear desde Fahrenheit (método de clase)
t2 = Temperatura.desde_fahrenheit(77)
print(f"Desde Fahrenheit: {t2}")

# Crear desde Kelvin (método de clase)
t3 = Temperatura.desde_kelvin(300)
print(f"Desde Kelvin: {t3}")

# Método estático (no necesita instancia)
print(f"¿-5°C es congelación? {Temperatura.es_congelacion(-5)}")

# ============================================================================
# 5.8 APLICACIÓN EN INGENIERÍA: COMPONENTES ELECTRÓNICOS
# ============================================================================

class ComponenteElectronico:
    """Clase base para componentes electrónicos."""

    contador = 0

    def __init__(self, nombre, valor, unidad):
        ComponenteElectronico.contador += 1
        self.id = ComponenteElectronico.contador
        self.nombre = nombre
        self.valor = valor
        self.unidad = unidad

    def __str__(self):
        return f"{self.nombre}: {self.valor} {self.unidad}"


class Resistencia(ComponenteElectronico):
    """Clase para resistencias."""

    def __init__(self, valor):
        super().__init__("Resistencia", valor, "Ω")

    def corriente(self, voltaje):
        """Calcula corriente según Ley de Ohm."""
        return voltaje / self.valor

    def potencia(self, voltaje):
        """Calcula potencia disipada."""
        return voltaje ** 2 / self.valor


class Capacitor(ComponenteElectronico):
    """Clase para capacitores."""

    def __init__(self, valor):
        super().__init__("Capacitor", valor, "F")

    def reactancia(self, frecuencia):
        """Calcula reactancia capacitiva."""
        import math
        return 1 / (2 * math.pi * frecuencia * self.valor)

    def energia(self, voltaje):
        """Calcula energía almacenada."""
        return 0.5 * self.valor * voltaje ** 2


class Circuito:
    """Clase para representar un circuito."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.componentes = []

    def agregar_componente(self, componente):
        self.componentes.append(componente)

    def listar_componentes(self):
        print(f"\nCircuito: {self.nombre}")
        print("-" * 30)
        for comp in self.componentes:
            print(f"  [{comp.id}] {comp}")


print("\n" + "="*50)
print("APLICACIÓN: COMPONENTES ELECTRÓNICOS")
print("="*50)

# Crear circuito
circuito = Circuito("Fuente de Alimentación")

# Agregar componentes
r1 = Resistencia(1000)
r2 = Resistencia(2200)
c1 = Capacitor(0.000001)  # 1µF

circuito.agregar_componente(r1)
circuito.agregar_componente(r2)
circuito.agregar_componente(c1)

circuito.listar_componentes()

# Cálculos
print(f"\nCálculos para R1 con 5V:")
print(f"  Corriente: {r1.corriente(5)*1000:.2f} mA")
print(f"  Potencia: {r1.potencia(5)*1000:.2f} mW")

print(f"\nCálculos para C1:")
print(f"  Reactancia @ 1kHz: {c1.reactancia(1000):.2f} Ω")
print(f"  Energía @ 10V: {c1.energia(10)*1e6:.2f} µJ")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:

1. CLASE Y OBJETO:
   class MiClase:
       def __init__(self, atributo):
           self.atributo = atributo

   objeto = MiClase(valor)

2. ENCAPSULAMIENTO:
   - _protegido (convención)
   - __privado (name mangling)
   - @property para getters/setters

3. HERENCIA:
   class Hija(Padre):
       def __init__(self):
           super().__init__()

4. POLIMORFISMO:
   - Mismo método, diferente implementación
   - Clases derivadas sobrescriben métodos

5. MÉTODOS ESPECIALES:
   - __init__, __str__, __repr__
   - __add__, __sub__, __mul__
   - __eq__, __len__, __abs__

6. MÉTODOS DE CLASE Y ESTÁTICOS:
   - @classmethod: Accede a la clase
   - @staticmethod: No accede a instancia ni clase

PRÓXIMO MÓDULO: Introducción a Arduino con Python
"""
