"""
================================================================================
MÓDULO 1: FUNDAMENTOS DE PYTHON
EJERCICIOS PRÁCTICOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================

INSTRUCCIONES:
- Resuelve cada ejercicio en el espacio indicado
- Prueba tu código antes de continuar al siguiente
- Las soluciones están en la carpeta 'soluciones'
================================================================================
"""

# ============================================================================
# EJERCICIO 1: PRESENTACIÓN PERSONAL
# Nivel: Básico
# ============================================================================
"""
Crea un programa que muestre tu información personal:
- Nombre completo
- Edad
- Carrera
- Universidad
- Semestre actual

Usa print() para mostrar cada dato en una línea separada.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 2: CALCULADORA DE RECTÁNGULO
# Nivel: Básico
# ============================================================================
"""
Solicita al usuario la base y altura de un rectángulo.
Calcula y muestra:
- El área (base * altura)
- El perímetro (2 * base + 2 * altura)

Muestra los resultados con 2 decimales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 3: CONVERSOR DE TEMPERATURA
# Nivel: Básico
# ============================================================================
"""
Crea un programa que convierta grados Celsius a Fahrenheit.
Fórmula: F = (C * 9/5) + 32

El usuario debe ingresar la temperatura en Celsius.
Muestra el resultado con 1 decimal.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 4: CALCULADORA DE PROMEDIO
# Nivel: Básico
# ============================================================================
"""
Solicita al usuario 3 calificaciones (pueden ser decimales).
Calcula y muestra el promedio de las tres calificaciones.
Muestra el resultado con 2 decimales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 5: DATOS DE UN ESTUDIANTE
# Nivel: Intermedio
# ============================================================================
"""
Crea un programa que solicite:
- Nombre del estudiante
- Matrícula (número)
- Calificación de Matemáticas
- Calificación de Física
- Calificación de Programación

Calcula el promedio y muestra toda la información
de forma organizada usando f-strings.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 6: CÁLCULO DE VELOCIDAD
# Nivel: Intermedio
# ============================================================================
"""
Un auto recorre cierta distancia en determinado tiempo.
Solicita al usuario:
- Distancia recorrida (en kilómetros)
- Tiempo empleado (en horas)

Calcula y muestra:
- Velocidad en km/h
- Velocidad en m/s (multiplicar km/h por 1000/3600)

Muestra los resultados con 2 decimales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 7: ÁREA DE UN TRIÁNGULO
# Nivel: Intermedio
# ============================================================================
"""
Calcula el área de un triángulo usando la fórmula de Herón:
Área = √(s(s-a)(s-b)(s-c))

Donde s = (a + b + c) / 2  (semiperímetro)
y a, b, c son los lados del triángulo.

Solicita los tres lados al usuario.
PISTA: Para la raíz cuadrada usa: numero ** 0.5
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 8: CONVERSOR DE MONEDA
# Nivel: Intermedio
# ============================================================================
"""
Crea un conversor de dólares a pesos mexicanos.
Solicita:
- Cantidad en dólares
- Tipo de cambio actual

Muestra:
- La cantidad en pesos mexicanos
- Un desglose si el usuario tuviera billetes de 500, 200, 100 y 50 pesos
  (usa división entera // y módulo %)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 9: CÁLCULO DE IMC
# Nivel: Intermedio
# ============================================================================
"""
El Índice de Masa Corporal (IMC) se calcula como:
IMC = peso (kg) / altura² (m)

Solicita peso y altura al usuario.
Muestra el IMC con 2 decimales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 10: RESISTENCIAS EN PARALELO
# Nivel: Avanzado (Aplicación en Ingeniería)
# ============================================================================
"""
En circuitos eléctricos, dos resistencias en paralelo tienen
una resistencia equivalente calculada como:

1/Req = 1/R1 + 1/R2
Por lo tanto: Req = (R1 * R2) / (R1 + R2)

Solicita los valores de R1 y R2 en Ohms.
Calcula y muestra la resistencia equivalente.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 11: LEY DE OHM
# Nivel: Avanzado (Aplicación en Ingeniería)
# ============================================================================
"""
La Ley de Ohm establece: V = I * R

Donde:
- V = Voltaje (Volts)
- I = Corriente (Amperes)
- R = Resistencia (Ohms)

Solicita al usuario el voltaje y la resistencia.
Calcula la corriente y la potencia (P = V * I).
Muestra los resultados con las unidades apropiadas.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 12: ECUACIÓN CUADRÁTICA (Parte 1)
# Nivel: Avanzado
# ============================================================================
"""
Para una ecuación cuadrática ax² + bx + c = 0,
el discriminante es: D = b² - 4ac

Solicita los coeficientes a, b y c.
Calcula y muestra el valor del discriminante.

NOTA: En el próximo módulo aprenderemos a determinar
el tipo de raíces según el valor del discriminante.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO INTEGRADOR: FICHA TÉCNICA DE UN AUTO
# Nivel: Avanzado
# ============================================================================
"""
Crea un programa completo que genere una ficha técnica.
Solicita:
- Marca del auto
- Modelo
- Año
- Precio en dólares
- Cilindrada del motor (cc)
- Consumo de combustible (km/litro)

Calcula:
- Precio en pesos (tipo de cambio: 17.50)
- Consumo en litros/100km
- Antigüedad del auto (año actual - año del auto)

Muestra toda la información de forma organizada y profesional.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# RETOS ADICIONALES (OPCIONALES)
# ============================================================================
"""
RETO 1: Calculadora de propinas
Solicita el total de la cuenta y el porcentaje de propina deseado.
Calcula la propina y el total a pagar.

RETO 2: Conversor de unidades de longitud
Convierte metros a: centímetros, pulgadas, pies y yardas.

RETO 3: Calculadora de tiempo
Convierte segundos a formato horas:minutos:segundos.
Ejemplo: 3665 segundos = 1:01:05

RETO 4: Cálculo de interés simple
Fórmula: I = C * r * t
Donde C=capital, r=tasa de interés, t=tiempo en años
"""

print("\n¡Felicitaciones por completar los ejercicios del Módulo 1!")
print("Verifica tus soluciones en la carpeta 'soluciones'")
