"""
================================================================================
MÓDULO 3: FUNCIONES Y MÓDULOS
Lección 1: Funciones, Parámetros y Módulos
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Definir y llamar funciones
- Comprender parámetros, argumentos y valores de retorno
- Usar funciones con valores por defecto y argumentos variables
- Crear y usar módulos propios
- Importar módulos de la biblioteca estándar

================================================================================
"""

# ============================================================================
# 3.1 ¿QUÉ ES UNA FUNCIÓN?
# ============================================================================
"""
Una función es un bloque de código reutilizable que realiza una tarea específica.

VENTAJAS:
- Reutilización de código
- Organización y legibilidad
- Facilita el mantenimiento
- Abstracción de complejidad

SINTAXIS BÁSICA:
def nombre_funcion(parametros):
    '''Documentación de la función'''
    código
    return valor
"""

# ============================================================================
# 3.2 DEFINICIÓN Y LLAMADA DE FUNCIONES
# ============================================================================

# Función sin parámetros ni retorno
def saludar():
    """Muestra un saludo simple"""
    print("¡Hola! Bienvenido al curso de Python")

# Llamar a la función
saludar()

# Función con parámetros
def saludar_persona(nombre):
    """Saluda a una persona específica"""
    print(f"¡Hola, {nombre}! Bienvenido al curso")

saludar_persona("María")
saludar_persona("Carlos")

# Función con múltiples parámetros
def presentar(nombre, edad, carrera):
    """Presenta a un estudiante"""
    print(f"Soy {nombre}, tengo {edad} años y estudio {carrera}")

presentar("Ana", 19, "Ingeniería Civil")

# ============================================================================
# 3.3 VALORES DE RETORNO
# ============================================================================

def sumar(a, b):
    """Retorna la suma de dos números"""
    return a + b

resultado = sumar(5, 3)
print(f"5 + 3 = {resultado}")

# Función con múltiples operaciones
def calcular_rectangulo(base, altura):
    """Calcula área y perímetro de un rectángulo"""
    area = base * altura
    perimetro = 2 * (base + altura)
    return area, perimetro  # Retorna una tupla

a, p = calcular_rectangulo(10, 5)
print(f"Área: {a}, Perímetro: {p}")

# Retorno múltiple como tupla
resultado_completo = calcular_rectangulo(10, 5)
print(f"Resultado: {resultado_completo}")
print(f"Área: {resultado_completo[0]}")

# ============================================================================
# 3.4 PARÁMETROS POR DEFECTO
# ============================================================================

def potencia(base, exponente=2):
    """Calcula base elevada al exponente (por defecto al cuadrado)"""
    return base ** exponente

print(f"3² = {potencia(3)}")       # Usa exponente=2
print(f"3³ = {potencia(3, 3)}")    # Usa exponente=3
print(f"2⁴ = {potencia(2, 4)}")    # Usa exponente=4

def crear_perfil(nombre, edad=18, ciudad="No especificada"):
    """Crea un perfil de usuario"""
    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Ciudad: {ciudad}")
    print("-" * 30)

crear_perfil("Juan")
crear_perfil("María", 20)
crear_perfil("Pedro", 25, "Guadalajara")

# ============================================================================
# 3.5 ARGUMENTOS NOMBRADOS
# ============================================================================

def info_estudiante(nombre, matricula, carrera, semestre):
    """Muestra información de un estudiante"""
    print(f"{nombre} - {matricula}")
    print(f"{carrera}, Semestre {semestre}")

# Argumentos posicionales (en orden)
info_estudiante("Ana López", "A12345", "Ingeniería", 3)

# Argumentos nombrados (en cualquier orden)
info_estudiante(
    carrera="Arquitectura",
    nombre="Carlos Ruiz",
    semestre=5,
    matricula="B67890"
)

# ============================================================================
# 3.6 ARGUMENTOS VARIABLES (*args y **kwargs)
# ============================================================================

# *args: Permite recibir múltiples argumentos posicionales
def sumar_todos(*numeros):
    """Suma cualquier cantidad de números"""
    total = 0
    for num in numeros:
        total += num
    return total

print(f"Suma: {sumar_todos(1, 2, 3)}")
print(f"Suma: {sumar_todos(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")

# **kwargs: Permite recibir múltiples argumentos nombrados
def mostrar_datos(**datos):
    """Muestra datos recibidos como argumentos nombrados"""
    for clave, valor in datos.items():
        print(f"  {clave}: {valor}")

print("\nDatos del estudiante:")
mostrar_datos(nombre="Luis", edad=20, carrera="Sistemas", promedio=9.2)

# Combinando *args y **kwargs
def funcion_completa(obligatorio, *args, **kwargs):
    """Función con todo tipo de parámetros"""
    print(f"Obligatorio: {obligatorio}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

funcion_completa("Hola", 1, 2, 3, nombre="Ana", edad=20)

# ============================================================================
# 3.7 ÁMBITO DE VARIABLES (SCOPE)
# ============================================================================

variable_global = "Soy global"

def funcion_scope():
    variable_local = "Soy local"
    print(f"Dentro de función: {variable_global}")
    print(f"Dentro de función: {variable_local}")

funcion_scope()
print(f"Fuera de función: {variable_global}")
# print(variable_local)  # ERROR: variable_local no existe aquí

# Modificar variable global (no recomendado)
contador = 0

def incrementar():
    global contador
    contador += 1

incrementar()
incrementar()
print(f"Contador: {contador}")  # 2

# ============================================================================
# 3.8 FUNCIONES LAMBDA (ANÓNIMAS)
# ============================================================================

# Función normal
def cuadrado(x):
    return x ** 2

# Función lambda equivalente
cuadrado_lambda = lambda x: x ** 2

print(f"Normal: {cuadrado(5)}")
print(f"Lambda: {cuadrado_lambda(5)}")

# Lambda con múltiples parámetros
suma_lambda = lambda a, b: a + b
print(f"Suma: {suma_lambda(10, 20)}")

# Lambda en funciones de orden superior
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x**2, numeros))
print(f"Cuadrados: {cuadrados}")

pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f"Pares: {pares}")

# ============================================================================
# 3.9 FUNCIONES DE ORDEN SUPERIOR
# ============================================================================

def aplicar_operacion(lista, operacion):
    """Aplica una función a cada elemento de la lista"""
    resultado = []
    for item in lista:
        resultado.append(operacion(item))
    return resultado

numeros = [1, 2, 3, 4, 5]

# Usando función nombrada
def duplicar(x):
    return x * 2

duplicados = aplicar_operacion(numeros, duplicar)
print(f"Duplicados: {duplicados}")

# Usando lambda
triplicados = aplicar_operacion(numeros, lambda x: x * 3)
print(f"Triplicados: {triplicados}")

# ============================================================================
# 3.10 RECURSIVIDAD
# ============================================================================

def factorial(n):
    """Calcula el factorial de n de forma recursiva"""
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"5! = {factorial(5)}")  # 120

def fibonacci(n):
    """Retorna el n-ésimo número de Fibonacci"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(f"Fibonacci(10) = {fibonacci(10)}")  # 55

# ============================================================================
# 3.11 DOCUMENTACIÓN DE FUNCIONES (DOCSTRINGS)
# ============================================================================

def calcular_imc(peso, altura):
    """
    Calcula el Índice de Masa Corporal (IMC).

    Parámetros:
    -----------
    peso : float
        Peso de la persona en kilogramos
    altura : float
        Altura de la persona en metros

    Retorna:
    --------
    float
        El valor del IMC calculado

    Ejemplo:
    --------
    >>> calcular_imc(70, 1.75)
    22.857142857142858
    """
    return peso / (altura ** 2)

# Ver documentación
print(calcular_imc.__doc__)
help(calcular_imc)

# ============================================================================
# 3.12 MÓDULOS - CREACIÓN Y USO
# ============================================================================
"""
Un módulo es un archivo .py que contiene código Python reutilizable.

CÓMO IMPORTAR:
- import modulo
- from modulo import funcion
- from modulo import *
- import modulo as alias
"""

# Importar módulo completo
import math

print(f"\nMódulo math:")
print(f"  Pi: {math.pi}")
print(f"  Raíz de 16: {math.sqrt(16)}")
print(f"  Seno de 90°: {math.sin(math.radians(90))}")

# Importar funciones específicas
from math import sqrt, pi, cos, sin

print(f"\nImportaciones específicas:")
print(f"  Raíz de 25: {sqrt(25)}")
print(f"  Coseno de 0: {cos(0)}")

# Importar con alias
import math as m

print(f"\nCon alias:")
print(f"  e = {m.e}")

# ============================================================================
# 3.13 MÓDULOS ÚTILES DE LA BIBLIOTECA ESTÁNDAR
# ============================================================================

# Módulo random
import random

print("\nMódulo random:")
print(f"  Número aleatorio (0-1): {random.random()}")
print(f"  Entero aleatorio (1-10): {random.randint(1, 10)}")
print(f"  Elección aleatoria: {random.choice(['rojo', 'verde', 'azul'])}")

# Módulo datetime
from datetime import datetime, date

print("\nMódulo datetime:")
print(f"  Fecha actual: {date.today()}")
print(f"  Fecha y hora: {datetime.now()}")
print(f"  Año actual: {datetime.now().year}")

# Módulo os
import os

print("\nMódulo os:")
print(f"  Directorio actual: {os.getcwd()}")
print(f"  Sistema operativo: {os.name}")

# ============================================================================
# 3.14 APLICACIÓN EN INGENIERÍA
# ============================================================================

def resistencia_paralelo(*resistencias):
    """
    Calcula la resistencia equivalente de resistencias en paralelo.

    1/Req = 1/R1 + 1/R2 + ... + 1/Rn
    """
    if not resistencias:
        return 0

    suma_inversas = sum(1/r for r in resistencias)
    return 1 / suma_inversas

def ley_ohm(voltaje=None, corriente=None, resistencia=None):
    """
    Calcula el valor faltante según la Ley de Ohm.
    V = I * R
    """
    if voltaje is None:
        return corriente * resistencia
    elif corriente is None:
        return voltaje / resistencia
    else:
        return voltaje / corriente

print("\n" + "="*50)
print("APLICACIONES DE INGENIERÍA")
print("="*50)

# Resistencias en paralelo
r_eq = resistencia_paralelo(100, 200, 300)
print(f"\nResistencia equivalente: {r_eq:.2f} Ω")

# Ley de Ohm
voltaje = ley_ohm(corriente=2, resistencia=50)
print(f"Voltaje calculado: {voltaje} V")

corriente = ley_ohm(voltaje=12, resistencia=100)
print(f"Corriente calculada: {corriente} A")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:

1. DEFINIR FUNCIÓN:
   def nombre(parametros):
       return valor

2. PARÁMETROS POR DEFECTO:
   def funcion(x, y=10):

3. ARGUMENTOS VARIABLES:
   *args - múltiples posicionales
   **kwargs - múltiples nombrados

4. FUNCIONES LAMBDA:
   lambda x: x * 2

5. RECURSIVIDAD:
   Función que se llama a sí misma

6. MÓDULOS:
   import modulo
   from modulo import funcion

PRÓXIMO MÓDULO: Estructuras de Datos (Listas, Tuplas, Diccionarios)
"""
