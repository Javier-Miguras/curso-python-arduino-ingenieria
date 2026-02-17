"""
================================================================================
MÓDULO 2: ESTRUCTURAS DE CONTROL
EJERCICIOS PRÁCTICOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# EJERCICIO 1: PAR O IMPAR
# Nivel: Básico
# ============================================================================
"""
Solicita un número al usuario y determina si es par o impar.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 2: MAYOR DE TRES NÚMEROS
# Nivel: Básico
# ============================================================================
"""
Solicita tres números al usuario y muestra cuál es el mayor.
Considera el caso cuando hay números iguales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 3: CALCULADORA SIMPLE
# Nivel: Básico
# ============================================================================
"""
Crea una calculadora que solicite dos números y una operación (+, -, *, /).
Realiza la operación correspondiente y muestra el resultado.
Maneja el caso de división por cero.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 4: CLASIFICACIÓN DE TRIÁNGULOS
# Nivel: Intermedio
# ============================================================================
"""
Solicita los tres lados de un triángulo y clasifícalo:
- Equilátero: tres lados iguales
- Isósceles: dos lados iguales
- Escaleno: todos los lados diferentes

Primero verifica si los lados forman un triángulo válido
(la suma de dos lados debe ser mayor al tercero).
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 5: ECUACIÓN CUADRÁTICA COMPLETA
# Nivel: Intermedio
# ============================================================================
"""
Resuelve la ecuación ax² + bx + c = 0
1. Calcula el discriminante
2. Determina el tipo de raíces:
   - Si D > 0: Dos raíces reales diferentes
   - Si D = 0: Una raíz real (doble)
   - Si D < 0: Raíces complejas (indica que no hay raíces reales)
3. Calcula y muestra las raíces si son reales
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 6: MENÚ DE OPCIONES
# Nivel: Intermedio
# ============================================================================
"""
Crea un menú con las siguientes opciones:
1. Calcular área de círculo
2. Calcular área de rectángulo
3. Calcular área de triángulo
4. Salir

El programa debe seguir mostrando el menú hasta que el usuario elija salir.
Usa un bucle while.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 7: TABLA DE MULTIPLICAR
# Nivel: Básico
# ============================================================================
"""
Solicita un número al usuario y muestra su tabla de multiplicar del 1 al 12.
Usa un bucle for.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 8: SUMA DE NÚMEROS PARES
# Nivel: Intermedio
# ============================================================================
"""
Calcula la suma de todos los números pares entre 1 y un número N
ingresado por el usuario.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 9: FACTORIAL
# Nivel: Intermedio
# ============================================================================
"""
Calcula el factorial de un número ingresado por el usuario.
Recuerda: n! = n × (n-1) × (n-2) × ... × 2 × 1
Ejemplo: 5! = 5 × 4 × 3 × 2 × 1 = 120
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 10: NÚMEROS PRIMOS
# Nivel: Intermedio
# ============================================================================
"""
Determina si un número ingresado por el usuario es primo.
Un número primo solo es divisible por 1 y por sí mismo.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 11: CONTADOR DE DÍGITOS
# Nivel: Intermedio
# ============================================================================
"""
Solicita un número entero positivo y cuenta cuántos dígitos tiene.
Ejemplo: 12345 tiene 5 dígitos
PISTA: Puedes dividir entre 10 sucesivamente.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 12: NÚMERO INVERSO
# Nivel: Intermedio
# ============================================================================
"""
Solicita un número entero positivo y muestra su reverso.
Ejemplo: 12345 → 54321
PISTA: Usa módulo (%) y división entera (//)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 13: PATRÓN DE PIRÁMIDE
# Nivel: Intermedio
# ============================================================================
"""
Solicita un número N y dibuja una pirámide de asteriscos:
Para N=5:
    *
   ***
  *****
 *******
*********
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 14: JUEGO DE ADIVINANZA
# Nivel: Intermedio
# ============================================================================
"""
El programa "piensa" un número del 1 al 100 (usa un número fijo por ahora).
El usuario intenta adivinarlo.
Después de cada intento, indica si el número es mayor o menor.
Cuenta los intentos y muestra el total al final.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 15: SERIE ARMÓNICA
# Nivel: Avanzado
# ============================================================================
"""
Calcula la suma de la serie armónica hasta N términos:
H = 1 + 1/2 + 1/3 + 1/4 + ... + 1/N
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 16: CONVERSIÓN BINARIO A DECIMAL
# Nivel: Avanzado
# ============================================================================
"""
Solicita un número binario (como string) y conviértelo a decimal.
Ejemplo: "1010" → 10
PISTA: Recorre cada dígito y multiplica por potencias de 2.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 17: SIMULADOR DE CAJERO ATM
# Nivel: Avanzado
# ============================================================================
"""
Crea un simulador de cajero automático:
- Saldo inicial: $10,000
- Opciones: Consultar saldo, Depositar, Retirar, Salir
- Validar que no se retire más del saldo disponible
- El programa termina al elegir Salir
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 18: NÚMEROS PERFECTOS
# Nivel: Avanzado
# ============================================================================
"""
Un número perfecto es igual a la suma de sus divisores propios.
Ejemplo: 6 = 1 + 2 + 3 (es perfecto)
        28 = 1 + 2 + 4 + 7 + 14 (es perfecto)

Encuentra todos los números perfectos menores a N (ingresado por el usuario).
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 19: SECUENCIA DE COLLATZ
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
La conjetura de Collatz dice que para cualquier número entero positivo:
- Si es par, dividir entre 2
- Si es impar, multiplicar por 3 y sumar 1
Eventualmente llegará a 1.

Solicita un número y muestra toda la secuencia hasta llegar a 1.
Cuenta cuántos pasos se necesitan.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 20: CONTROL DE TEMPERATURA (Simulación Arduino)
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Simula un sistema de control de temperatura:
- Temperatura deseada: 25°C
- Rango aceptable: ±2°C (23-27°C)
- Simula lecturas de temperatura (el usuario ingresa valores)
- Si T < 23: Mostrar "CALENTADOR: ON"
- Si T > 27: Mostrar "ENFRIADOR: ON"
- Si está en rango: Mostrar "SISTEMA ESTABLE"
- El programa termina al ingresar -999
"""

# TU CÓDIGO AQUÍ:




print("\n¡Felicitaciones por completar los ejercicios del Módulo 2!")
