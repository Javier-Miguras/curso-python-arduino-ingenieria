"""
================================================================================
MÓDULO 1: FUNDAMENTOS DE PYTHON
SOLUCIONES DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# SOLUCIÓN EJERCICIO 1: PRESENTACIÓN PERSONAL
# ============================================================================

print("="*50)
print("INFORMACIÓN PERSONAL")
print("="*50)
print("Nombre: Juan Carlos García López")
print("Edad: 18 años")
print("Carrera: Ingeniería en Sistemas Computacionales")
print("Universidad: Universidad Tecnológica Nacional")
print("Semestre: Primero")
print("="*50)

# ============================================================================
# SOLUCIÓN EJERCICIO 2: CALCULADORA DE RECTÁNGULO
# ============================================================================

print("\n" + "="*50)
print("CALCULADORA DE RECTÁNGULO")
print("="*50)

base = float(input("Ingresa la base del rectángulo: "))
altura = float(input("Ingresa la altura del rectángulo: "))

area = base * altura
perimetro = 2 * base + 2 * altura

print(f"\nResultados:")
print(f"  Área: {area:.2f} unidades cuadradas")
print(f"  Perímetro: {perimetro:.2f} unidades")

# ============================================================================
# SOLUCIÓN EJERCICIO 3: CONVERSOR DE TEMPERATURA
# ============================================================================

print("\n" + "="*50)
print("CONVERSOR DE TEMPERATURA")
print("="*50)

celsius = float(input("Ingresa la temperatura en Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"\n{celsius}°C equivale a {fahrenheit:.1f}°F")

# ============================================================================
# SOLUCIÓN EJERCICIO 4: CALCULADORA DE PROMEDIO
# ============================================================================

print("\n" + "="*50)
print("CALCULADORA DE PROMEDIO")
print("="*50)

cal1 = float(input("Ingresa la primera calificación: "))
cal2 = float(input("Ingresa la segunda calificación: "))
cal3 = float(input("Ingresa la tercera calificación: "))

promedio = (cal1 + cal2 + cal3) / 3

print(f"\nEl promedio de las calificaciones es: {promedio:.2f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 5: DATOS DE UN ESTUDIANTE
# ============================================================================

print("\n" + "="*50)
print("SISTEMA DE REGISTRO DE ESTUDIANTE")
print("="*50)

nombre = input("Nombre del estudiante: ")
matricula = input("Matrícula: ")
cal_mate = float(input("Calificación de Matemáticas: "))
cal_fisica = float(input("Calificación de Física: "))
cal_prog = float(input("Calificación de Programación: "))

promedio = (cal_mate + cal_fisica + cal_prog) / 3

print("\n" + "="*50)
print("BOLETA DE CALIFICACIONES")
print("="*50)
print(f"Estudiante: {nombre}")
print(f"Matrícula: {matricula}")
print("-"*50)
print(f"Matemáticas:   {cal_mate:.1f}")
print(f"Física:        {cal_fisica:.1f}")
print(f"Programación:  {cal_prog:.1f}")
print("-"*50)
print(f"PROMEDIO:      {promedio:.2f}")
print("="*50)

# ============================================================================
# SOLUCIÓN EJERCICIO 6: CÁLCULO DE VELOCIDAD
# ============================================================================

print("\n" + "="*50)
print("CALCULADORA DE VELOCIDAD")
print("="*50)

distancia = float(input("Distancia recorrida (km): "))
tiempo = float(input("Tiempo empleado (horas): "))

velocidad_kmh = distancia / tiempo
velocidad_ms = velocidad_kmh * (1000 / 3600)

print(f"\nResultados:")
print(f"  Velocidad: {velocidad_kmh:.2f} km/h")
print(f"  Velocidad: {velocidad_ms:.2f} m/s")

# ============================================================================
# SOLUCIÓN EJERCICIO 7: ÁREA DE UN TRIÁNGULO (Fórmula de Herón)
# ============================================================================

print("\n" + "="*50)
print("ÁREA DE TRIÁNGULO - FÓRMULA DE HERÓN")
print("="*50)

lado_a = float(input("Ingresa el lado a: "))
lado_b = float(input("Ingresa el lado b: "))
lado_c = float(input("Ingresa el lado c: "))

# Semiperímetro
s = (lado_a + lado_b + lado_c) / 2

# Área usando fórmula de Herón
area = (s * (s - lado_a) * (s - lado_b) * (s - lado_c)) ** 0.5

print(f"\nTriángulo con lados: {lado_a}, {lado_b}, {lado_c}")
print(f"Semiperímetro: {s:.2f}")
print(f"Área: {area:.2f} unidades cuadradas")

# ============================================================================
# SOLUCIÓN EJERCICIO 8: CONVERSOR DE MONEDA
# ============================================================================

print("\n" + "="*50)
print("CONVERSOR DE DÓLARES A PESOS")
print("="*50)

dolares = float(input("Cantidad en dólares: "))
tipo_cambio = float(input("Tipo de cambio actual: "))

pesos = dolares * tipo_cambio

# Desglose de billetes
restante = int(pesos)
billetes_500 = restante // 500
restante = restante % 500
billetes_200 = restante // 200
restante = restante % 200
billetes_100 = restante // 100
restante = restante % 100
billetes_50 = restante // 50
sobrante = restante % 50

print(f"\n${dolares:.2f} USD = ${pesos:.2f} MXN")
print("\nDesglose en billetes:")
print(f"  Billetes de $500: {billetes_500}")
print(f"  Billetes de $200: {billetes_200}")
print(f"  Billetes de $100: {billetes_100}")
print(f"  Billetes de $50:  {billetes_50}")
print(f"  Sobrante:         ${sobrante}")

# ============================================================================
# SOLUCIÓN EJERCICIO 9: CÁLCULO DE IMC
# ============================================================================

print("\n" + "="*50)
print("CALCULADORA DE IMC")
print("="*50)

peso = float(input("Ingresa tu peso (kg): "))
altura = float(input("Ingresa tu altura (m): "))

imc = peso / (altura ** 2)

print(f"\nTu IMC es: {imc:.2f}")
print("\nReferencia:")
print("  < 18.5:     Bajo peso")
print("  18.5 - 24.9: Peso normal")
print("  25.0 - 29.9: Sobrepeso")
print("  >= 30.0:    Obesidad")

# ============================================================================
# SOLUCIÓN EJERCICIO 10: RESISTENCIAS EN PARALELO
# ============================================================================

print("\n" + "="*50)
print("RESISTENCIAS EN PARALELO")
print("="*50)

r1 = float(input("Valor de R1 (Ohms): "))
r2 = float(input("Valor de R2 (Ohms): "))

r_equivalente = (r1 * r2) / (r1 + r2)

print(f"\nR1 = {r1} Ω")
print(f"R2 = {r2} Ω")
print(f"Resistencia equivalente = {r_equivalente:.2f} Ω")

# ============================================================================
# SOLUCIÓN EJERCICIO 11: LEY DE OHM
# ============================================================================

print("\n" + "="*50)
print("LEY DE OHM")
print("="*50)

voltaje = float(input("Voltaje (V): "))
resistencia = float(input("Resistencia (Ω): "))

corriente = voltaje / resistencia
potencia = voltaje * corriente

print(f"\nResultados del circuito:")
print(f"  Voltaje:     {voltaje:.2f} V")
print(f"  Resistencia: {resistencia:.2f} Ω")
print(f"  Corriente:   {corriente:.4f} A ({corriente*1000:.2f} mA)")
print(f"  Potencia:    {potencia:.4f} W ({potencia*1000:.2f} mW)")

# ============================================================================
# SOLUCIÓN EJERCICIO 12: ECUACIÓN CUADRÁTICA (Discriminante)
# ============================================================================

print("\n" + "="*50)
print("ECUACIÓN CUADRÁTICA - DISCRIMINANTE")
print("="*50)

print("Para la ecuación ax² + bx + c = 0")
a = float(input("Coeficiente a: "))
b = float(input("Coeficiente b: "))
c = float(input("Coeficiente c: "))

discriminante = b**2 - 4*a*c

print(f"\nEcuación: {a}x² + {b}x + {c} = 0")
print(f"Discriminante (D = b² - 4ac): {discriminante:.2f}")

# ============================================================================
# SOLUCIÓN EJERCICIO INTEGRADOR: FICHA TÉCNICA DE UN AUTO
# ============================================================================

print("\n" + "="*60)
print("         SISTEMA DE FICHA TÉCNICA VEHICULAR")
print("="*60)

marca = input("Marca del auto: ")
modelo = input("Modelo: ")
anio = int(input("Año: "))
precio_usd = float(input("Precio en dólares: "))
cilindrada = float(input("Cilindrada del motor (cc): "))
consumo_km_litro = float(input("Consumo de combustible (km/litro): "))

# Cálculos
tipo_cambio = 17.50
precio_mxn = precio_usd * tipo_cambio
consumo_lt_100km = 100 / consumo_km_litro
anio_actual = 2024
antiguedad = anio_actual - anio

print("\n" + "="*60)
print("              FICHA TÉCNICA DEL VEHÍCULO")
print("="*60)
print(f"  Marca:              {marca}")
print(f"  Modelo:             {modelo}")
print(f"  Año:                {anio}")
print(f"  Antigüedad:         {antiguedad} años")
print("-"*60)
print("  MOTOR")
print(f"  Cilindrada:         {cilindrada:.0f} cc ({cilindrada/1000:.1f} L)")
print(f"  Consumo:            {consumo_km_litro:.1f} km/L")
print(f"  Consumo:            {consumo_lt_100km:.1f} L/100km")
print("-"*60)
print("  PRECIO")
print(f"  USD:                ${precio_usd:,.2f}")
print(f"  MXN (TC {tipo_cambio}):    ${precio_mxn:,.2f}")
print("="*60)

print("\n¡Todas las soluciones han sido mostradas!")
