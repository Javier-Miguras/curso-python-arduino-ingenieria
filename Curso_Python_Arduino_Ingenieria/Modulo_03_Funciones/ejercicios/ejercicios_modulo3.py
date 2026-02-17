"""
================================================================================
MÓDULO 3: FUNCIONES Y MÓDULOS
EJERCICIOS PRÁCTICOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# EJERCICIO 1: SALUDO PERSONALIZADO
# Nivel: Básico
# ============================================================================
"""
Crea una función 'saludar' que reciba un nombre y un saludo opcional
(por defecto "Hola"). Debe retornar el mensaje completo.
Ejemplo: saludar("Juan") → "Hola, Juan!"
         saludar("Ana", "Buenos días") → "Buenos días, Ana!"
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 2: ÁREA DE FIGURAS
# Nivel: Básico
# ============================================================================
"""
Crea las siguientes funciones:
- area_rectangulo(base, altura)
- area_triangulo(base, altura)
- area_circulo(radio)
- area_trapecio(base_mayor, base_menor, altura)

Cada función debe retornar el área correspondiente.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 3: VALIDADOR DE NÚMEROS
# Nivel: Básico
# ============================================================================
"""
Crea las siguientes funciones que retornen True o False:
- es_par(numero)
- es_positivo(numero)
- es_primo(numero)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 4: CONVERSOR DE TEMPERATURA
# Nivel: Básico
# ============================================================================
"""
Crea funciones para convertir temperaturas:
- celsius_a_fahrenheit(c)
- fahrenheit_a_celsius(f)
- celsius_a_kelvin(c)
- kelvin_a_celsius(k)

Fórmulas:
F = C * 9/5 + 32
K = C + 273.15
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 5: CALCULADORA DE ESTADÍSTICAS
# Nivel: Intermedio
# ============================================================================
"""
Crea una función 'estadisticas' que reciba una cantidad variable de números
(*args) y retorne un diccionario con:
- suma
- promedio
- minimo
- maximo
- cantidad
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 6: FACTORIAL Y COMBINATORIA
# Nivel: Intermedio
# ============================================================================
"""
Crea funciones para:
- factorial(n): Calcula n!
- permutaciones(n, r): Calcula nPr = n! / (n-r)!
- combinaciones(n, r): Calcula nCr = n! / (r! * (n-r)!)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 7: FIBONACCI
# Nivel: Intermedio
# ============================================================================
"""
Crea dos versiones de Fibonacci:
- fibonacci_recursivo(n): Retorna el n-ésimo término (recursivo)
- fibonacci_lista(n): Retorna una lista con los primeros n términos
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 8: VALIDADOR DE CONTRASEÑA
# Nivel: Intermedio
# ============================================================================
"""
Crea una función 'validar_password' que verifique si una contraseña es válida.
Reglas:
- Mínimo 8 caracteres
- Al menos una mayúscula
- Al menos una minúscula
- Al menos un número

Retorna True si es válida, False si no lo es.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 9: MÁXIMO COMÚN DIVISOR
# Nivel: Intermedio
# ============================================================================
"""
Crea funciones para:
- mcd(a, b): Máximo común divisor usando el algoritmo de Euclides
- mcm(a, b): Mínimo común múltiplo (mcm = a * b / mcd)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 10: GENERADOR DE CONTRASEÑAS
# Nivel: Intermedio
# ============================================================================
"""
Crea una función 'generar_password' con parámetros opcionales:
- longitud (por defecto 12)
- usar_mayusculas (por defecto True)
- usar_numeros (por defecto True)
- usar_simbolos (por defecto False)

Usa el módulo random.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 11: CALCULADORA CIENTÍFICA
# Nivel: Intermedio
# ============================================================================
"""
Crea un módulo de calculadora con funciones:
- raiz_cuadrada(n)
- raiz_n(n, indice)
- logaritmo(n, base=10)
- seno(angulo_grados)
- coseno(angulo_grados)
- tangente(angulo_grados)

Usa el módulo math.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 12: CONVERSOR DE UNIDADES
# Nivel: Intermedio
# ============================================================================
"""
Crea funciones de conversión de unidades:

Longitud:
- metros_a_pies(m)
- pies_a_metros(ft)
- km_a_millas(km)
- millas_a_km(mi)

Peso:
- kg_a_libras(kg)
- libras_a_kg(lb)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 13: FUNCIONES LAMBDA
# Nivel: Intermedio
# ============================================================================
"""
Usa funciones lambda para:
1. Crear una función que calcule el cubo de un número
2. Filtrar números pares de una lista
3. Ordenar una lista de tuplas por el segundo elemento
4. Calcular el promedio de una lista
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 14: DECORADOR SIMPLE
# Nivel: Avanzado
# ============================================================================
"""
Crea un decorador 'medir_tiempo' que muestre cuánto tiempo
tarda en ejecutarse una función.

Usa el módulo time.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 15: CIRCUITOS ELÉCTRICOS
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Crea funciones para cálculos de circuitos:
- resistencia_serie(*resistencias)
- resistencia_paralelo(*resistencias)
- ley_ohm(v=None, i=None, r=None)  # Calcula el faltante
- potencia_electrica(v=None, i=None, r=None, p=None)  # P = V*I = I²R = V²/R
- divisor_voltaje(vin, r1, r2)  # Vout = Vin * R2 / (R1 + R2)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 16: FÍSICA - MOVIMIENTO RECTILÍNEO
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Crea funciones para cinemática:
- velocidad_final(v0, a, t)      # v = v0 + at
- posicion(x0, v0, a, t)         # x = x0 + v0*t + 0.5*a*t²
- velocidad_desde_posicion(v0, a, x)  # v² = v0² + 2ax
- tiempo_caida_libre(h, g=9.81)  # t = sqrt(2h/g)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 17: CÁLCULO NUMÉRICO
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Implementa métodos numéricos:
- derivada_numerica(f, x, h=0.0001)  # f'(x) ≈ (f(x+h) - f(x)) / h
- integral_trapecios(f, a, b, n=100)  # Integral por método de trapecios
- raiz_newton(f, f_prima, x0, tolerancia=1e-6)  # Método Newton-Raphson
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 18: GENERADOR DE REPORTES
# Nivel: Avanzado
# ============================================================================
"""
Crea una función 'generar_reporte' que reciba:
- titulo
- **datos (datos variables)

Debe retornar un string formateado como reporte.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 19: MÓDULO DE MATRICES (Sin NumPy)
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Crea funciones para operaciones con matrices (listas de listas):
- crear_matriz(filas, columnas, valor=0)
- sumar_matrices(A, B)
- multiplicar_escalar(matriz, escalar)
- transponer(matriz)
- multiplicar_matrices(A, B)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 20: SISTEMA DE MENÚ CON FUNCIONES
# Nivel: Avanzado
# ============================================================================
"""
Crea un sistema de menú que use funciones para cada opción:
1. Calculadora básica
2. Conversor de temperaturas
3. Calculadora de áreas
4. Salir

Cada opción debe llamar a una función específica.
Usa un diccionario para mapear opciones a funciones.
"""

# TU CÓDIGO AQUÍ:




print("\n¡Felicitaciones por completar los ejercicios del Módulo 3!")
