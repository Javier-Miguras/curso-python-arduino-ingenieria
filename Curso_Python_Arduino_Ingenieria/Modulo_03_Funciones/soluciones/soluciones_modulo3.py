"""
================================================================================
MÓDULO 3: FUNCIONES Y MÓDULOS
SOLUCIONES DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

import math
import random
import time

# ============================================================================
# SOLUCIÓN EJERCICIO 1: SALUDO PERSONALIZADO
# ============================================================================
print("="*50)
print("EJERCICIO 1: SALUDO PERSONALIZADO")
print("="*50)

def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}!"

print(saludar("Juan"))
print(saludar("Ana", "Buenos días"))

# ============================================================================
# SOLUCIÓN EJERCICIO 2: ÁREA DE FIGURAS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 2: ÁREA DE FIGURAS")
print("="*50)

def area_rectangulo(base, altura):
    return base * altura

def area_triangulo(base, altura):
    return (base * altura) / 2

def area_circulo(radio):
    return math.pi * radio ** 2

def area_trapecio(base_mayor, base_menor, altura):
    return ((base_mayor + base_menor) * altura) / 2

print(f"Área rectángulo (5x3): {area_rectangulo(5, 3)}")
print(f"Área triángulo (6x4): {area_triangulo(6, 4)}")
print(f"Área círculo (r=5): {area_circulo(5):.2f}")
print(f"Área trapecio (8,4,5): {area_trapecio(8, 4, 5)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 3: VALIDADOR DE NÚMEROS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 3: VALIDADOR DE NÚMEROS")
print("="*50)

def es_par(numero):
    return numero % 2 == 0

def es_positivo(numero):
    return numero > 0

def es_primo(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

print(f"¿10 es par? {es_par(10)}")
print(f"¿-5 es positivo? {es_positivo(-5)}")
print(f"¿17 es primo? {es_primo(17)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 4: CONVERSOR DE TEMPERATURA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 4: CONVERSOR DE TEMPERATURA")
print("="*50)

def celsius_a_fahrenheit(c):
    return c * 9/5 + 32

def fahrenheit_a_celsius(f):
    return (f - 32) * 5/9

def celsius_a_kelvin(c):
    return c + 273.15

def kelvin_a_celsius(k):
    return k - 273.15

print(f"25°C = {celsius_a_fahrenheit(25):.1f}°F")
print(f"77°F = {fahrenheit_a_celsius(77):.1f}°C")
print(f"0°C = {celsius_a_kelvin(0):.2f}K")

# ============================================================================
# SOLUCIÓN EJERCICIO 5: CALCULADORA DE ESTADÍSTICAS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 5: ESTADÍSTICAS")
print("="*50)

def estadisticas(*numeros):
    if not numeros:
        return {"error": "No se proporcionaron números"}
    return {
        "suma": sum(numeros),
        "promedio": sum(numeros) / len(numeros),
        "minimo": min(numeros),
        "maximo": max(numeros),
        "cantidad": len(numeros)
    }

resultado = estadisticas(10, 20, 30, 40, 50)
for clave, valor in resultado.items():
    print(f"  {clave}: {valor}")

# ============================================================================
# SOLUCIÓN EJERCICIO 6: FACTORIAL Y COMBINATORIA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 6: FACTORIAL Y COMBINATORIA")
print("="*50)

def factorial(n):
    if n <= 1:
        return 1
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

def permutaciones(n, r):
    return factorial(n) // factorial(n - r)

def combinaciones(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))

print(f"5! = {factorial(5)}")
print(f"P(5,3) = {permutaciones(5, 3)}")
print(f"C(5,3) = {combinaciones(5, 3)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 7: FIBONACCI
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 7: FIBONACCI")
print("="*50)

def fibonacci_recursivo(n):
    if n <= 1:
        return n
    return fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2)

def fibonacci_lista(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    lista = [0, 1]
    for i in range(2, n):
        lista.append(lista[-1] + lista[-2])
    return lista

print(f"Fibonacci(10) = {fibonacci_recursivo(10)}")
print(f"Lista Fibonacci(10) = {fibonacci_lista(10)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 8: VALIDADOR DE CONTRASEÑA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 8: VALIDADOR DE CONTRASEÑA")
print("="*50)

def validar_password(password):
    if len(password) < 8:
        return False
    tiene_mayuscula = any(c.isupper() for c in password)
    tiene_minuscula = any(c.islower() for c in password)
    tiene_numero = any(c.isdigit() for c in password)
    return tiene_mayuscula and tiene_minuscula and tiene_numero

print(f"'abc123' válida: {validar_password('abc123')}")
print(f"'Abc12345' válida: {validar_password('Abc12345')}")

# ============================================================================
# SOLUCIÓN EJERCICIO 9: MCD Y MCM
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 9: MCD Y MCM")
print("="*50)

def mcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mcm(a, b):
    return abs(a * b) // mcd(a, b)

print(f"MCD(48, 18) = {mcd(48, 18)}")
print(f"MCM(48, 18) = {mcm(48, 18)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 10: GENERADOR DE CONTRASEÑAS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 10: GENERADOR DE CONTRASEÑAS")
print("="*50)

def generar_password(longitud=12, usar_mayusculas=True, usar_numeros=True, usar_simbolos=False):
    caracteres = "abcdefghijklmnopqrstuvwxyz"
    if usar_mayusculas:
        caracteres += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if usar_numeros:
        caracteres += "0123456789"
    if usar_simbolos:
        caracteres += "!@#$%^&*"

    return ''.join(random.choice(caracteres) for _ in range(longitud))

print(f"Password básica: {generar_password()}")
print(f"Password con símbolos: {generar_password(16, usar_simbolos=True)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 11: CALCULADORA CIENTÍFICA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 11: CALCULADORA CIENTÍFICA")
print("="*50)

def raiz_cuadrada(n):
    return math.sqrt(n)

def raiz_n(n, indice):
    return n ** (1/indice)

def logaritmo(n, base=10):
    return math.log(n, base)

def seno(angulo_grados):
    return math.sin(math.radians(angulo_grados))

def coseno(angulo_grados):
    return math.cos(math.radians(angulo_grados))

def tangente(angulo_grados):
    return math.tan(math.radians(angulo_grados))

print(f"√16 = {raiz_cuadrada(16)}")
print(f"∛27 = {raiz_n(27, 3)}")
print(f"log₁₀(100) = {logaritmo(100)}")
print(f"sin(30°) = {seno(30):.4f}")
print(f"cos(60°) = {coseno(60):.4f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 12: CONVERSOR DE UNIDADES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 12: CONVERSOR DE UNIDADES")
print("="*50)

def metros_a_pies(m):
    return m * 3.28084

def pies_a_metros(ft):
    return ft / 3.28084

def km_a_millas(km):
    return km * 0.621371

def millas_a_km(mi):
    return mi / 0.621371

def kg_a_libras(kg):
    return kg * 2.20462

def libras_a_kg(lb):
    return lb / 2.20462

print(f"10 metros = {metros_a_pies(10):.2f} pies")
print(f"100 km = {km_a_millas(100):.2f} millas")
print(f"70 kg = {kg_a_libras(70):.2f} libras")

# ============================================================================
# SOLUCIÓN EJERCICIO 13: FUNCIONES LAMBDA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 13: FUNCIONES LAMBDA")
print("="*50)

# 1. Cubo de un número
cubo = lambda x: x ** 3
print(f"Cubo de 3: {cubo(3)}")

# 2. Filtrar pares
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f"Pares: {pares}")

# 3. Ordenar tuplas por segundo elemento
tuplas = [(1, 3), (4, 1), (2, 2)]
ordenadas = sorted(tuplas, key=lambda x: x[1])
print(f"Ordenadas: {ordenadas}")

# 4. Promedio
promedio = lambda lista: sum(lista) / len(lista)
print(f"Promedio: {promedio([10, 20, 30, 40, 50])}")

# ============================================================================
# SOLUCIÓN EJERCICIO 14: DECORADOR SIMPLE
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 14: DECORADOR MEDIR TIEMPO")
print("="*50)

def medir_tiempo(funcion):
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = funcion(*args, **kwargs)
        fin = time.time()
        print(f"Tiempo de ejecución de {funcion.__name__}: {fin - inicio:.6f} segundos")
        return resultado
    return wrapper

@medir_tiempo
def suma_lenta(n):
    total = 0
    for i in range(n):
        total += i
    return total

resultado = suma_lenta(100000)
print(f"Resultado: {resultado}")

# ============================================================================
# SOLUCIÓN EJERCICIO 15: CIRCUITOS ELÉCTRICOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 15: CIRCUITOS ELÉCTRICOS")
print("="*50)

def resistencia_serie(*resistencias):
    return sum(resistencias)

def resistencia_paralelo(*resistencias):
    if not resistencias:
        return 0
    return 1 / sum(1/r for r in resistencias)

def ley_ohm(v=None, i=None, r=None):
    if v is None:
        return i * r
    elif i is None:
        return v / r
    else:
        return v / i

def divisor_voltaje(vin, r1, r2):
    return vin * r2 / (r1 + r2)

print(f"Serie (100, 200, 300): {resistencia_serie(100, 200, 300)} Ω")
print(f"Paralelo (100, 200): {resistencia_paralelo(100, 200):.2f} Ω")
print(f"V = I*R (2A, 50Ω): {ley_ohm(i=2, r=50)} V")
print(f"Divisor (12V, 1kΩ, 2kΩ): {divisor_voltaje(12, 1000, 2000)} V")

# ============================================================================
# SOLUCIÓN EJERCICIO 16: FÍSICA - MOVIMIENTO RECTILÍNEO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 16: CINEMÁTICA")
print("="*50)

def velocidad_final(v0, a, t):
    return v0 + a * t

def posicion(x0, v0, a, t):
    return x0 + v0 * t + 0.5 * a * t**2

def velocidad_desde_posicion(v0, a, x):
    return math.sqrt(v0**2 + 2 * a * x)

def tiempo_caida_libre(h, g=9.81):
    return math.sqrt(2 * h / g)

print(f"v = v0 + at (0, 10, 5): {velocidad_final(0, 10, 5)} m/s")
print(f"x = x0 + v0t + 0.5at² (0, 0, 10, 5): {posicion(0, 0, 10, 5)} m")
print(f"Tiempo caída libre (100m): {tiempo_caida_libre(100):.2f} s")

# ============================================================================
# SOLUCIÓN EJERCICIO 17: CÁLCULO NUMÉRICO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 17: CÁLCULO NUMÉRICO")
print("="*50)

def derivada_numerica(f, x, h=0.0001):
    return (f(x + h) - f(x)) / h

def integral_trapecios(f, a, b, n=100):
    h = (b - a) / n
    suma = (f(a) + f(b)) / 2
    for i in range(1, n):
        suma += f(a + i * h)
    return suma * h

def raiz_newton(f, f_prima, x0, tolerancia=1e-6, max_iter=100):
    x = x0
    for _ in range(max_iter):
        fx = f(x)
        fpx = f_prima(x)
        if abs(fpx) < 1e-12:
            break
        x_nuevo = x - fx / fpx
        if abs(x_nuevo - x) < tolerancia:
            return x_nuevo
        x = x_nuevo
    return x

# Ejemplo: derivada de x²
f = lambda x: x**2
print(f"Derivada de x² en x=3: {derivada_numerica(f, 3):.4f}")

# Integral de x² de 0 a 1
print(f"Integral de x² de 0 a 1: {integral_trapecios(f, 0, 1):.6f}")

# Raíz de x² - 2 (√2)
f = lambda x: x**2 - 2
fp = lambda x: 2*x
print(f"√2 (Newton): {raiz_newton(f, fp, 1.5):.6f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 18: GENERADOR DE REPORTES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 18: GENERADOR DE REPORTES")
print("="*50)

def generar_reporte(titulo, **datos):
    linea = "=" * 50
    reporte = f"\n{linea}\n{titulo.upper():^50}\n{linea}\n"
    for clave, valor in datos.items():
        clave_formateada = clave.replace("_", " ").title()
        reporte += f"  {clave_formateada}: {valor}\n"
    reporte += linea
    return reporte

print(generar_reporte(
    "Reporte de Ventas",
    vendedor="Juan Pérez",
    total_ventas=15000,
    comision="5%",
    fecha="2024-03-15"
))

# ============================================================================
# SOLUCIÓN EJERCICIO 19: MÓDULO DE MATRICES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 19: OPERACIONES CON MATRICES")
print("="*50)

def crear_matriz(filas, columnas, valor=0):
    return [[valor for _ in range(columnas)] for _ in range(filas)]

def sumar_matrices(A, B):
    filas = len(A)
    columnas = len(A[0])
    return [[A[i][j] + B[i][j] for j in range(columnas)] for i in range(filas)]

def multiplicar_escalar(matriz, escalar):
    return [[elem * escalar for elem in fila] for fila in matriz]

def transponer(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])
    return [[matriz[i][j] for i in range(filas)] for j in range(columnas)]

def multiplicar_matrices(A, B):
    filas_A = len(A)
    columnas_A = len(A[0])
    columnas_B = len(B[0])
    resultado = crear_matriz(filas_A, columnas_B)
    for i in range(filas_A):
        for j in range(columnas_B):
            for k in range(columnas_A):
                resultado[i][j] += A[i][k] * B[k][j]
    return resultado

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print(f"Matriz A: {A}")
print(f"Matriz B: {B}")
print(f"A + B: {sumar_matrices(A, B)}")
print(f"A * 2: {multiplicar_escalar(A, 2)}")
print(f"Transpuesta A: {transponer(A)}")
print(f"A × B: {multiplicar_matrices(A, B)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 20: SISTEMA DE MENÚ
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 20: SISTEMA DE MENÚ")
print("="*50)

def calculadora_basica():
    print("\n--- CALCULADORA ---")
    a = float(input("Primer número: "))
    op = input("Operación (+,-,*,/): ")
    b = float(input("Segundo número: "))
    operaciones = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else "Error: división por cero"
    }
    resultado = operaciones.get(op, lambda x, y: "Operación inválida")(a, b)
    print(f"Resultado: {resultado}")

def conversor_temp():
    print("\n--- CONVERSOR DE TEMPERATURA ---")
    temp = float(input("Temperatura en Celsius: "))
    print(f"{temp}°C = {celsius_a_fahrenheit(temp):.1f}°F")
    print(f"{temp}°C = {celsius_a_kelvin(temp):.2f}K")

def calculadora_areas():
    print("\n--- CALCULADORA DE ÁREAS ---")
    print("1. Círculo  2. Rectángulo  3. Triángulo")
    opcion = input("Opción: ")
    if opcion == "1":
        r = float(input("Radio: "))
        print(f"Área: {area_circulo(r):.2f}")
    elif opcion == "2":
        b = float(input("Base: "))
        h = float(input("Altura: "))
        print(f"Área: {area_rectangulo(b, h):.2f}")
    elif opcion == "3":
        b = float(input("Base: "))
        h = float(input("Altura: "))
        print(f"Área: {area_triangulo(b, h):.2f}")

def menu_principal():
    opciones = {
        "1": calculadora_basica,
        "2": conversor_temp,
        "3": calculadora_areas
    }

    while True:
        print("\n" + "="*30)
        print("MENÚ PRINCIPAL")
        print("="*30)
        print("1. Calculadora básica")
        print("2. Conversor de temperaturas")
        print("3. Calculadora de áreas")
        print("4. Salir")

        opcion = input("Selecciona opción: ")

        if opcion == "4":
            print("¡Hasta luego!")
            break
        elif opcion in opciones:
            opciones[opcion]()
        else:
            print("Opción no válida")

# Descomentar para probar el menú:
# menu_principal()

print("\n¡Todas las soluciones del Módulo 3 completadas!")
