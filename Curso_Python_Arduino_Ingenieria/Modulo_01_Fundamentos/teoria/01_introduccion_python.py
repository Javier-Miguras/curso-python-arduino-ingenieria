"""
================================================================================
MÓDULO 1: FUNDAMENTOS DE PYTHON
Lección 1: Introducción a Python
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Comprender qué es Python y por qué es importante en ingeniería
- Instalar y configurar el entorno de desarrollo
- Escribir y ejecutar el primer programa
- Entender la sintaxis básica de Python

================================================================================
"""

# ============================================================================
# 1.1 ¿QUÉ ES PYTHON?
# ============================================================================
"""
Python es un lenguaje de programación de alto nivel, interpretado y de
propósito general. Fue creado por Guido van Rossum en 1991.

CARACTERÍSTICAS PRINCIPALES:
- Sintaxis clara y legible
- Multiplataforma (Windows, Linux, Mac)
- Gran cantidad de bibliotecas
- Ideal para principiantes
- Muy usado en ingeniería, ciencia de datos e IA

¿POR QUÉ PYTHON EN INGENIERÍA?
- Automatización de tareas
- Análisis de datos y visualización
- Control de dispositivos (Arduino, Raspberry Pi)
- Simulaciones y cálculos científicos
- Inteligencia Artificial y Machine Learning
"""

# ============================================================================
# 1.2 TU PRIMER PROGRAMA
# ============================================================================

# La función print() muestra texto en pantalla
print("¡Hola, Mundo!")
print("Bienvenido al curso de Python para Ingeniería")

# ============================================================================
# 1.3 COMENTARIOS EN PYTHON
# ============================================================================

# Esto es un comentario de una línea (se usa el símbolo #)

"""
Esto es un comentario
de múltiples líneas
usando triple comilla
"""

'''
También funciona con
comillas simples triples
'''

# ============================================================================
# 1.4 VARIABLES Y TIPOS DE DATOS BÁSICOS
# ============================================================================

# Las variables almacenan datos en memoria
# Python es de tipado dinámico (no necesitas declarar el tipo)

# Números enteros (int)
edad = 18
anio_ingreso = 2024
cantidad_materias = 6

# Números decimales (float)
promedio = 8.5
pi = 3.14159
temperatura = -5.3

# Cadenas de texto (str)
nombre = "Juan Pérez"
carrera = 'Ingeniería en Sistemas'
universidad = """Universidad
Nacional"""

# Booleanos (bool) - Verdadero o Falso
es_estudiante = True
tiene_beca = False

# Mostrar el tipo de una variable
print(type(edad))           # <class 'int'>
print(type(promedio))       # <class 'float'>
print(type(nombre))         # <class 'str'>
print(type(es_estudiante))  # <class 'bool'>

# ============================================================================
# 1.5 OPERACIONES BÁSICAS
# ============================================================================

# Operaciones aritméticas
a = 10
b = 3

suma = a + b           # 13
resta = a - b          # 7
multiplicacion = a * b # 30
division = a / b       # 3.333...
division_entera = a // b  # 3 (solo parte entera)
modulo = a % b         # 1 (residuo de la división)
potencia = a ** b      # 1000 (10 elevado a 3)

print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
print(f"División: {division}")
print(f"División entera: {division_entera}")
print(f"Módulo (residuo): {modulo}")
print(f"Potencia: {potencia}")

# ============================================================================
# 1.6 ENTRADA DE DATOS POR TECLADO
# ============================================================================

# La función input() permite recibir datos del usuario
# NOTA: input() siempre retorna un string (texto)

nombre_usuario = input("¿Cuál es tu nombre? ")
print(f"¡Hola, {nombre_usuario}!")

# Para números, debemos convertir el string
edad_texto = input("¿Cuántos años tienes? ")
edad_numero = int(edad_texto)  # Convertir a entero
print(f"En 10 años tendrás {edad_numero + 10} años")

# Forma abreviada
peso = float(input("¿Cuál es tu peso en kg? "))
print(f"Tu peso es: {peso} kg")

# ============================================================================
# 1.7 FORMATEO DE CADENAS
# ============================================================================

nombre = "María"
edad = 20
promedio = 9.567

# Método 1: f-strings (recomendado, Python 3.6+)
mensaje1 = f"Hola {nombre}, tienes {edad} años"
print(mensaje1)

# Formato con decimales
print(f"Tu promedio es: {promedio:.2f}")  # 9.57 (2 decimales)

# Método 2: format()
mensaje2 = "Hola {}, tienes {} años".format(nombre, edad)
print(mensaje2)

# Método 3: Concatenación (menos recomendado)
mensaje3 = "Hola " + nombre + ", tienes " + str(edad) + " años"
print(mensaje3)

# ============================================================================
# 1.8 EJERCICIO DEMOSTRATIVO
# ============================================================================

print("\n" + "="*50)
print("CALCULADORA DE ÁREA DE CÍRCULO")
print("="*50)

radio = float(input("Ingresa el radio del círculo: "))
PI = 3.14159

area = PI * radio ** 2
perimetro = 2 * PI * radio

print(f"\nResultados para un círculo de radio {radio}:")
print(f"  - Área: {area:.2f} unidades cuadradas")
print(f"  - Perímetro: {perimetro:.2f} unidades")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:
1. print() - Mostrar información en pantalla
2. input() - Recibir datos del usuario
3. Variables - Almacenan datos (no necesitan tipo explícito)
4. Tipos básicos: int, float, str, bool
5. Operadores: +, -, *, /, //, %, **
6. Conversión de tipos: int(), float(), str()
7. f-strings para formateo: f"texto {variable}"

PRÓXIMO MÓDULO: Estructuras de Control (if, elif, else)
"""
