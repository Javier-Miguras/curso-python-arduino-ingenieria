"""
================================================================================
MÓDULO 2: ESTRUCTURAS DE CONTROL
SOLUCIONES DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# SOLUCIÓN EJERCICIO 1: PAR O IMPAR
# ============================================================================
print("="*50)
print("EJERCICIO 1: PAR O IMPAR")
print("="*50)

numero = int(input("Ingresa un número: "))
if numero % 2 == 0:
    print(f"{numero} es PAR")
else:
    print(f"{numero} es IMPAR")

# ============================================================================
# SOLUCIÓN EJERCICIO 2: MAYOR DE TRES NÚMEROS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 2: MAYOR DE TRES NÚMEROS")
print("="*50)

a = float(input("Primer número: "))
b = float(input("Segundo número: "))
c = float(input("Tercer número: "))

if a >= b and a >= c:
    mayor = a
elif b >= a and b >= c:
    mayor = b
else:
    mayor = c

print(f"El mayor es: {mayor}")

# ============================================================================
# SOLUCIÓN EJERCICIO 3: CALCULADORA SIMPLE
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 3: CALCULADORA SIMPLE")
print("="*50)

num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))
operacion = input("Operación (+, -, *, /): ")

if operacion == "+":
    resultado = num1 + num2
    print(f"{num1} + {num2} = {resultado}")
elif operacion == "-":
    resultado = num1 - num2
    print(f"{num1} - {num2} = {resultado}")
elif operacion == "*":
    resultado = num1 * num2
    print(f"{num1} * {num2} = {resultado}")
elif operacion == "/":
    if num2 != 0:
        resultado = num1 / num2
        print(f"{num1} / {num2} = {resultado}")
    else:
        print("Error: División por cero")
else:
    print("Operación no válida")

# ============================================================================
# SOLUCIÓN EJERCICIO 4: CLASIFICACIÓN DE TRIÁNGULOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 4: CLASIFICACIÓN DE TRIÁNGULOS")
print("="*50)

a = float(input("Lado a: "))
b = float(input("Lado b: "))
c = float(input("Lado c: "))

# Verificar si es un triángulo válido
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        tipo = "EQUILÁTERO"
    elif a == b or b == c or a == c:
        tipo = "ISÓSCELES"
    else:
        tipo = "ESCALENO"
    print(f"Es un triángulo {tipo}")
else:
    print("Los lados NO forman un triángulo válido")

# ============================================================================
# SOLUCIÓN EJERCICIO 5: ECUACIÓN CUADRÁTICA COMPLETA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 5: ECUACIÓN CUADRÁTICA")
print("="*50)

print("Ecuación: ax² + bx + c = 0")
a = float(input("Coeficiente a: "))
b = float(input("Coeficiente b: "))
c = float(input("Coeficiente c: "))

discriminante = b**2 - 4*a*c

print(f"\nDiscriminante: {discriminante}")

if discriminante > 0:
    x1 = (-b + discriminante**0.5) / (2*a)
    x2 = (-b - discriminante**0.5) / (2*a)
    print(f"Dos raíces reales diferentes:")
    print(f"  x1 = {x1:.4f}")
    print(f"  x2 = {x2:.4f}")
elif discriminante == 0:
    x = -b / (2*a)
    print(f"Una raíz real (doble):")
    print(f"  x = {x:.4f}")
else:
    print("No hay raíces reales (raíces complejas)")
    parte_real = -b / (2*a)
    parte_imag = (abs(discriminante)**0.5) / (2*a)
    print(f"  x1 = {parte_real:.4f} + {parte_imag:.4f}i")
    print(f"  x2 = {parte_real:.4f} - {parte_imag:.4f}i")

# ============================================================================
# SOLUCIÓN EJERCICIO 6: MENÚ DE OPCIONES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 6: MENÚ DE ÁREAS")
print("="*50)

PI = 3.14159

while True:
    print("\n--- MENÚ DE ÁREAS ---")
    print("1. Área de círculo")
    print("2. Área de rectángulo")
    print("3. Área de triángulo")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        radio = float(input("Radio del círculo: "))
        area = PI * radio ** 2
        print(f"Área = {area:.2f}")
    elif opcion == "2":
        base = float(input("Base del rectángulo: "))
        altura = float(input("Altura del rectángulo: "))
        area = base * altura
        print(f"Área = {area:.2f}")
    elif opcion == "3":
        base = float(input("Base del triángulo: "))
        altura = float(input("Altura del triángulo: "))
        area = (base * altura) / 2
        print(f"Área = {area:.2f}")
    elif opcion == "4":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida")

# ============================================================================
# SOLUCIÓN EJERCICIO 7: TABLA DE MULTIPLICAR
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 7: TABLA DE MULTIPLICAR")
print("="*50)

numero = int(input("Ingresa un número: "))

print(f"\nTabla del {numero}:")
for i in range(1, 13):
    print(f"{numero} x {i:2} = {numero * i:3}")

# ============================================================================
# SOLUCIÓN EJERCICIO 8: SUMA DE NÚMEROS PARES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 8: SUMA DE PARES")
print("="*50)

n = int(input("Ingresa N: "))
suma = 0

for i in range(2, n + 1, 2):
    suma += i

print(f"Suma de pares del 1 al {n}: {suma}")

# ============================================================================
# SOLUCIÓN EJERCICIO 9: FACTORIAL
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 9: FACTORIAL")
print("="*50)

n = int(input("Calcular factorial de: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(f"{n}! = {factorial}")

# ============================================================================
# SOLUCIÓN EJERCICIO 10: NÚMEROS PRIMOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 10: NÚMERO PRIMO")
print("="*50)

numero = int(input("Ingresa un número: "))
es_primo = True

if numero < 2:
    es_primo = False
else:
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            es_primo = False
            break

if es_primo:
    print(f"{numero} es PRIMO")
else:
    print(f"{numero} NO es primo")

# ============================================================================
# SOLUCIÓN EJERCICIO 11: CONTADOR DE DÍGITOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 11: CONTADOR DE DÍGITOS")
print("="*50)

numero = int(input("Ingresa un número: "))
numero_original = numero
contador = 0

if numero == 0:
    contador = 1
else:
    while numero > 0:
        contador += 1
        numero //= 10

print(f"El número {numero_original} tiene {contador} dígitos")

# ============================================================================
# SOLUCIÓN EJERCICIO 12: NÚMERO INVERSO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 12: NÚMERO INVERSO")
print("="*50)

numero = int(input("Ingresa un número: "))
numero_original = numero
inverso = 0

while numero > 0:
    digito = numero % 10
    inverso = inverso * 10 + digito
    numero //= 10

print(f"El inverso de {numero_original} es {inverso}")

# ============================================================================
# SOLUCIÓN EJERCICIO 13: PATRÓN DE PIRÁMIDE
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 13: PIRÁMIDE")
print("="*50)

n = int(input("Altura de la pirámide: "))

for i in range(1, n + 1):
    espacios = " " * (n - i)
    asteriscos = "*" * (2 * i - 1)
    print(espacios + asteriscos)

# ============================================================================
# SOLUCIÓN EJERCICIO 14: JUEGO DE ADIVINANZA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 14: ADIVINA EL NÚMERO")
print("="*50)

numero_secreto = 42  # Número fijo
intentos = 0

print("Adivina el número (1-100)")

while True:
    intento = int(input("Tu intento: "))
    intentos += 1

    if intento == numero_secreto:
        print(f"¡CORRECTO! Lo lograste en {intentos} intentos")
        break
    elif intento < numero_secreto:
        print("El número es MAYOR")
    else:
        print("El número es MENOR")

# ============================================================================
# SOLUCIÓN EJERCICIO 15: SERIE ARMÓNICA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 15: SERIE ARMÓNICA")
print("="*50)

n = int(input("Número de términos: "))
suma = 0

for i in range(1, n + 1):
    suma += 1 / i

print(f"H({n}) = {suma:.6f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 16: BINARIO A DECIMAL
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 16: BINARIO A DECIMAL")
print("="*50)

binario = input("Ingresa número binario: ")
decimal = 0
posicion = len(binario) - 1

for digito in binario:
    decimal += int(digito) * (2 ** posicion)
    posicion -= 1

print(f"{binario} (binario) = {decimal} (decimal)")

# ============================================================================
# SOLUCIÓN EJERCICIO 17: CAJERO ATM
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 17: CAJERO ATM")
print("="*50)

saldo = 10000

while True:
    print("\n--- CAJERO AUTOMÁTICO ---")
    print("1. Consultar saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        print(f"Tu saldo es: ${saldo:,.2f}")
    elif opcion == "2":
        monto = float(input("Monto a depositar: $"))
        if monto > 0:
            saldo += monto
            print(f"Depósito exitoso. Nuevo saldo: ${saldo:,.2f}")
        else:
            print("Monto inválido")
    elif opcion == "3":
        monto = float(input("Monto a retirar: $"))
        if monto > saldo:
            print("Saldo insuficiente")
        elif monto > 0:
            saldo -= monto
            print(f"Retiro exitoso. Nuevo saldo: ${saldo:,.2f}")
        else:
            print("Monto inválido")
    elif opcion == "4":
        print("Gracias por usar el cajero. ¡Hasta luego!")
        break
    else:
        print("Opción no válida")

# ============================================================================
# SOLUCIÓN EJERCICIO 18: NÚMEROS PERFECTOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 18: NÚMEROS PERFECTOS")
print("="*50)

n = int(input("Buscar perfectos menores a: "))

print(f"\nNúmeros perfectos menores a {n}:")
for num in range(2, n):
    suma_divisores = 0
    for i in range(1, num):
        if num % i == 0:
            suma_divisores += i
    if suma_divisores == num:
        print(f"  {num}")

# ============================================================================
# SOLUCIÓN EJERCICIO 19: SECUENCIA DE COLLATZ
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 19: SECUENCIA DE COLLATZ")
print("="*50)

numero = int(input("Ingresa un número: "))
pasos = 0

print(f"\nSecuencia de Collatz para {numero}:")
print(numero, end="")

while numero != 1:
    if numero % 2 == 0:
        numero = numero // 2
    else:
        numero = numero * 3 + 1
    print(f" → {numero}", end="")
    pasos += 1

print(f"\n\nPasos necesarios: {pasos}")

# ============================================================================
# SOLUCIÓN EJERCICIO 20: CONTROL DE TEMPERATURA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 20: CONTROL DE TEMPERATURA")
print("="*50)

TEMP_DESEADA = 25
TOLERANCIA = 2
TEMP_MIN = TEMP_DESEADA - TOLERANCIA
TEMP_MAX = TEMP_DESEADA + TOLERANCIA

print(f"Sistema de Control de Temperatura")
print(f"Temperatura objetivo: {TEMP_DESEADA}°C (±{TOLERANCIA}°C)")
print("Ingresa -999 para terminar\n")

while True:
    temperatura = float(input("Temperatura actual: "))

    if temperatura == -999:
        print("Sistema apagado")
        break

    if temperatura < TEMP_MIN:
        print(f"  T={temperatura}°C → CALENTADOR: ON")
    elif temperatura > TEMP_MAX:
        print(f"  T={temperatura}°C → ENFRIADOR: ON")
    else:
        print(f"  T={temperatura}°C → SISTEMA ESTABLE")

print("\n¡Todas las soluciones completadas!")
