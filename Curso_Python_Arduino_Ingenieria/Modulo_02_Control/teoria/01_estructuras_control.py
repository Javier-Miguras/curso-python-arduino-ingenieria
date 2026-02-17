"""
================================================================================
MÓDULO 2: ESTRUCTURAS DE CONTROL
Lección 1: Condicionales y Bucles
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Comprender y usar estructuras condicionales (if, elif, else)
- Dominar los operadores de comparación y lógicos
- Implementar bucles while y for
- Controlar el flujo con break, continue y pass

================================================================================
"""

# ============================================================================
# 2.1 OPERADORES DE COMPARACIÓN
# ============================================================================

a = 10
b = 5

print("Operadores de comparación:")
print(f"a = {a}, b = {b}")
print(f"a == b (igual a): {a == b}")           # False
print(f"a != b (diferente de): {a != b}")      # True
print(f"a > b (mayor que): {a > b}")           # True
print(f"a < b (menor que): {a < b}")           # False
print(f"a >= b (mayor o igual): {a >= b}")     # True
print(f"a <= b (menor o igual): {a <= b}")     # False

# ============================================================================
# 2.2 OPERADORES LÓGICOS
# ============================================================================

x = True
y = False

print("\nOperadores lógicos:")
print(f"x = {x}, y = {y}")
print(f"x and y (Y lógico): {x and y}")    # False
print(f"x or y (O lógico): {x or y}")      # True
print(f"not x (negación): {not x}")        # False

# Ejemplo práctico
edad = 20
tiene_licencia = True

puede_conducir = edad >= 18 and tiene_licencia
print(f"\n¿Puede conducir? {puede_conducir}")

# ============================================================================
# 2.3 ESTRUCTURA IF-ELIF-ELSE
# ============================================================================

print("\n" + "="*50)
print("ESTRUCTURA CONDICIONAL")
print("="*50)

# Ejemplo 1: Condicional simple
numero = int(input("Ingresa un número: "))

if numero > 0:
    print("El número es positivo")
elif numero < 0:
    print("El número es negativo")
else:
    print("El número es cero")

# Ejemplo 2: Calificación
calificacion = float(input("\nIngresa tu calificación (0-100): "))

if calificacion >= 90:
    letra = "A"
    mensaje = "¡Excelente!"
elif calificacion >= 80:
    letra = "B"
    mensaje = "Muy bien"
elif calificacion >= 70:
    letra = "C"
    mensaje = "Bien"
elif calificacion >= 60:
    letra = "D"
    mensaje = "Suficiente"
else:
    letra = "F"
    mensaje = "Reprobado"

print(f"Tu calificación es: {letra} - {mensaje}")

# ============================================================================
# 2.4 CONDICIONALES ANIDADOS
# ============================================================================

print("\n" + "="*50)
print("SISTEMA DE CLASIFICACIÓN")
print("="*50)

edad = int(input("Ingresa tu edad: "))
genero = input("Género (M/F): ").upper()

if edad < 18:
    if genero == "M":
        categoria = "Juvenil Masculino"
    else:
        categoria = "Juvenil Femenino"
else:
    if genero == "M":
        categoria = "Adulto Masculino"
    else:
        categoria = "Adulto Femenino"

print(f"Tu categoría es: {categoria}")

# ============================================================================
# 2.5 OPERADOR TERNARIO
# ============================================================================

# Forma compacta de if-else en una línea
numero = 15
resultado = "par" if numero % 2 == 0 else "impar"
print(f"\nEl número {numero} es {resultado}")

# Útil para asignaciones condicionales
edad = 20
estado = "mayor de edad" if edad >= 18 else "menor de edad"
print(f"Estado: {estado}")

# ============================================================================
# 2.6 BUCLE WHILE
# ============================================================================

print("\n" + "="*50)
print("BUCLE WHILE")
print("="*50)

# Ejemplo 1: Contador simple
print("\nContando del 1 al 5:")
contador = 1
while contador <= 5:
    print(f"  {contador}")
    contador += 1  # Equivale a: contador = contador + 1

# Ejemplo 2: Suma de números
print("\nSuma de números (ingresa 0 para terminar):")
suma = 0
while True:
    numero = float(input("Número: "))
    if numero == 0:
        break  # Salir del bucle
    suma += numero

print(f"La suma total es: {suma}")

# Ejemplo 3: Validación de entrada
while True:
    edad = int(input("\nIngresa tu edad (0-120): "))
    if 0 <= edad <= 120:
        print(f"Edad válida: {edad}")
        break
    else:
        print("Error: Edad fuera de rango. Intenta de nuevo.")

# ============================================================================
# 2.7 BUCLE FOR
# ============================================================================

print("\n" + "="*50)
print("BUCLE FOR")
print("="*50)

# Ejemplo 1: Iterar sobre un rango
print("\nTabla del 5:")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# Ejemplo 2: range() con diferentes parámetros
print("\nrange(5):", end=" ")
for i in range(5):  # 0, 1, 2, 3, 4
    print(i, end=" ")

print("\nrange(2, 8):", end=" ")
for i in range(2, 8):  # 2, 3, 4, 5, 6, 7
    print(i, end=" ")

print("\nrange(0, 10, 2):", end=" ")
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 (de 2 en 2)
    print(i, end=" ")

print("\nrange(10, 0, -1):", end=" ")
for i in range(10, 0, -1):  # 10, 9, 8, ..., 1 (cuenta regresiva)
    print(i, end=" ")

# Ejemplo 3: Iterar sobre una cadena
print("\n\nLetras de 'Python':")
for letra in "Python":
    print(f"  {letra}")

# Ejemplo 4: Iterar sobre una lista
print("\nFrutas:")
frutas = ["manzana", "naranja", "plátano", "uva"]
for fruta in frutas:
    print(f"  - {fruta}")

# ============================================================================
# 2.8 CONTROL DE BUCLES: break, continue, pass
# ============================================================================

print("\n" + "="*50)
print("CONTROL DE BUCLES")
print("="*50)

# break: Termina el bucle inmediatamente
print("\nEjemplo de break (buscar el 5):")
for i in range(1, 10):
    if i == 5:
        print(f"  ¡Encontrado el {i}! Saliendo del bucle.")
        break
    print(f"  Buscando... {i}")

# continue: Salta a la siguiente iteración
print("\nEjemplo de continue (saltar números pares):")
for i in range(1, 8):
    if i % 2 == 0:
        continue  # Saltar este número
    print(f"  Número impar: {i}")

# pass: No hace nada (placeholder)
print("\nEjemplo de pass:")
for i in range(3):
    if i == 1:
        pass  # Aquí irá código después
    print(f"  Iteración {i}")

# ============================================================================
# 2.9 BUCLES ANIDADOS
# ============================================================================

print("\n" + "="*50)
print("BUCLES ANIDADOS")
print("="*50)

# Ejemplo 1: Tabla de multiplicar completa
print("\nTabla de multiplicar (1-5):")
for i in range(1, 6):
    print(f"\nTabla del {i}:")
    for j in range(1, 11):
        print(f"  {i} x {j} = {i*j}")

# Ejemplo 2: Patrón de asteriscos
print("\nTriángulo de asteriscos:")
for i in range(1, 6):
    print("*" * i)

# Ejemplo 3: Matriz
print("\nCoordenadas de matriz 3x3:")
for fila in range(3):
    for columna in range(3):
        print(f"({fila},{columna})", end=" ")
    print()  # Salto de línea

# ============================================================================
# 2.10 ELSE EN BUCLES
# ============================================================================

print("\n" + "="*50)
print("ELSE EN BUCLES")
print("="*50)

# El else se ejecuta si el bucle termina normalmente (sin break)
print("\nBuscando número primo:")
numero = 17
es_primo = True

for i in range(2, numero):
    if numero % i == 0:
        es_primo = False
        print(f"{numero} no es primo (divisible por {i})")
        break
else:
    print(f"{numero} es primo")

# ============================================================================
# 2.11 APLICACIÓN EN INGENIERÍA: SERIE DE FIBONACCI
# ============================================================================

print("\n" + "="*50)
print("SERIE DE FIBONACCI")
print("="*50)

n = int(input("¿Cuántos términos de Fibonacci? "))

a, b = 0, 1
print(f"\nPrimeros {n} términos de Fibonacci:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

# ============================================================================
# 2.12 APLICACIÓN: CÁLCULO ITERATIVO (Método de Newton-Raphson)
# ============================================================================

print("\n\n" + "="*50)
print("RAÍZ CUADRADA - MÉTODO DE NEWTON")
print("="*50)

numero = float(input("Calcular raíz cuadrada de: "))
tolerancia = 0.0001

# Aproximación inicial
aproximacion = numero / 2

iteraciones = 0
while True:
    nueva_aproximacion = (aproximacion + numero / aproximacion) / 2
    iteraciones += 1

    if abs(nueva_aproximacion - aproximacion) < tolerancia:
        break

    aproximacion = nueva_aproximacion

print(f"\nRaíz cuadrada de {numero} ≈ {aproximacion:.6f}")
print(f"Iteraciones necesarias: {iteraciones}")
print(f"Verificación: {aproximacion:.6f}² = {aproximacion**2:.6f}")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:

1. OPERADORES DE COMPARACIÓN:
   ==, !=, <, >, <=, >=

2. OPERADORES LÓGICOS:
   and, or, not

3. CONDICIONALES:
   if condicion:
       código
   elif otra_condicion:
       código
   else:
       código

4. BUCLE WHILE:
   while condicion:
       código

5. BUCLE FOR:
   for variable in secuencia:
       código

6. CONTROL DE BUCLES:
   - break: Termina el bucle
   - continue: Salta a la siguiente iteración
   - pass: No hace nada (placeholder)

7. range(inicio, fin, paso):
   Genera secuencia de números

PRÓXIMO MÓDULO: Funciones y Módulos
"""
