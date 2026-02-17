"""
================================================================================
MÓDULO 4: ESTRUCTURAS DE DATOS
Lección 1: Listas, Tuplas, Diccionarios y Conjuntos
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Dominar las listas y sus operaciones
- Comprender las tuplas y su inmutabilidad
- Usar diccionarios para datos clave-valor
- Aplicar conjuntos para operaciones matemáticas
- Elegir la estructura adecuada para cada problema

================================================================================
"""

# ============================================================================
# 4.1 LISTAS - INTRODUCCIÓN
# ============================================================================
"""
Las listas son colecciones ordenadas y mutables de elementos.
Pueden contener elementos de diferentes tipos.
"""

# Crear listas
lista_vacia = []
numeros = [1, 2, 3, 4, 5]
frutas = ["manzana", "naranja", "plátano"]
mixta = [1, "texto", 3.14, True, [1, 2, 3]]

print("="*50)
print("LISTAS")
print("="*50)
print(f"Lista vacía: {lista_vacia}")
print(f"Números: {numeros}")
print(f"Frutas: {frutas}")
print(f"Mixta: {mixta}")

# ============================================================================
# 4.2 ACCESO A ELEMENTOS DE LISTAS
# ============================================================================

colores = ["rojo", "verde", "azul", "amarillo", "naranja"]

print(f"\nLista: {colores}")
print(f"Primer elemento (índice 0): {colores[0]}")
print(f"Tercer elemento (índice 2): {colores[2]}")
print(f"Último elemento (índice -1): {colores[-1]}")
print(f"Penúltimo (índice -2): {colores[-2]}")

# Slicing (rebanado)
print(f"\nSlicing:")
print(f"colores[1:3]: {colores[1:3]}")    # ['verde', 'azul']
print(f"colores[:3]: {colores[:3]}")       # Primeros 3
print(f"colores[2:]: {colores[2:]}")       # Desde índice 2
print(f"colores[::2]: {colores[::2]}")     # Cada 2 elementos
print(f"colores[::-1]: {colores[::-1]}")   # Invertida

# ============================================================================
# 4.3 MODIFICACIÓN DE LISTAS
# ============================================================================

numeros = [1, 2, 3, 4, 5]
print(f"\nOriginal: {numeros}")

# Modificar elemento
numeros[0] = 10
print(f"Después de numeros[0] = 10: {numeros}")

# Agregar elementos
numeros.append(6)          # Al final
print(f"Después de append(6): {numeros}")

numeros.insert(1, 15)      # En posición específica
print(f"Después de insert(1, 15): {numeros}")

numeros.extend([7, 8, 9])  # Agregar varios
print(f"Después de extend([7,8,9]): {numeros}")

# Eliminar elementos
numeros.remove(15)         # Por valor
print(f"Después de remove(15): {numeros}")

elemento = numeros.pop()   # Elimina y retorna el último
print(f"Después de pop(): {numeros}, elemento: {elemento}")

elemento = numeros.pop(0)  # Elimina y retorna índice específico
print(f"Después de pop(0): {numeros}, elemento: {elemento}")

del numeros[0]             # Eliminar por índice
print(f"Después de del numeros[0]: {numeros}")

# ============================================================================
# 4.4 MÉTODOS DE LISTAS
# ============================================================================

numeros = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print(f"\n--- MÉTODOS DE LISTAS ---")
print(f"Lista original: {numeros}")

print(f"Longitud: {len(numeros)}")
print(f"Contar 5's: {numeros.count(5)}")
print(f"Índice del 9: {numeros.index(9)}")
print(f"Suma: {sum(numeros)}")
print(f"Máximo: {max(numeros)}")
print(f"Mínimo: {min(numeros)}")

# Ordenar
numeros_copia = numeros.copy()
numeros_copia.sort()
print(f"Ordenada: {numeros_copia}")

numeros_copia.sort(reverse=True)
print(f"Ordenada descendente: {numeros_copia}")

# Función sorted (no modifica original)
print(f"sorted(): {sorted(numeros)}")
print(f"Original sin cambios: {numeros}")

# Invertir
numeros.reverse()
print(f"Invertida: {numeros}")

# Limpiar
copia = numeros.copy()
copia.clear()
print(f"Después de clear(): {copia}")

# ============================================================================
# 4.5 LISTAS POR COMPRENSIÓN
# ============================================================================

print(f"\n--- LISTAS POR COMPRENSIÓN ---")

# Forma tradicional
cuadrados_tradicional = []
for i in range(1, 6):
    cuadrados_tradicional.append(i ** 2)

# Lista por comprensión
cuadrados = [i ** 2 for i in range(1, 6)]
print(f"Cuadrados: {cuadrados}")

# Con condición
pares = [i for i in range(10) if i % 2 == 0]
print(f"Pares: {pares}")

# Con expresión condicional
tipo = ["par" if i % 2 == 0 else "impar" for i in range(5)]
print(f"Tipo: {tipo}")

# Matrices
matriz = [[i*3+j for j in range(3)] for i in range(3)]
print(f"Matriz: {matriz}")

# ============================================================================
# 4.6 TUPLAS
# ============================================================================
"""
Las tuplas son colecciones ordenadas e INMUTABLES.
Se usan para datos que no deben cambiar.
"""

print(f"\n" + "="*50)
print("TUPLAS")
print("="*50)

# Crear tuplas
tupla_vacia = ()
tupla_un_elemento = (5,)  # La coma es necesaria
coordenadas = (10, 20)
rgb = (255, 128, 0)
datos = ("Juan", 25, "Ingeniería", 9.5)

print(f"Coordenadas: {coordenadas}")
print(f"RGB: {rgb}")
print(f"Datos: {datos}")

# Acceso (igual que listas)
print(f"\nPrimer elemento: {datos[0]}")
print(f"Último: {datos[-1]}")
print(f"Slicing: {datos[1:3]}")

# Desempaquetado
nombre, edad, carrera, promedio = datos
print(f"\nDesempaquetado:")
print(f"  Nombre: {nombre}")
print(f"  Edad: {edad}")
print(f"  Carrera: {carrera}")
print(f"  Promedio: {promedio}")

# Desempaquetado con *
primero, *resto = (1, 2, 3, 4, 5)
print(f"\nprimero: {primero}, resto: {resto}")

# Tuplas son inmutables
# coordenadas[0] = 15  # ERROR!

# Métodos
numeros_tupla = (1, 2, 3, 2, 4, 2, 5)
print(f"\nContar 2's: {numeros_tupla.count(2)}")
print(f"Índice de 4: {numeros_tupla.index(4)}")

# ============================================================================
# 4.7 DICCIONARIOS
# ============================================================================
"""
Los diccionarios almacenan pares clave-valor.
Las claves deben ser únicas e inmutables.
"""

print(f"\n" + "="*50)
print("DICCIONARIOS")
print("="*50)

# Crear diccionarios
dict_vacio = {}
estudiante = {
    "nombre": "María García",
    "edad": 20,
    "carrera": "Ingeniería en Sistemas",
    "semestre": 3,
    "promedio": 9.2
}

print(f"Estudiante: {estudiante}")

# Acceso a valores
print(f"\nNombre: {estudiante['nombre']}")
print(f"Promedio: {estudiante['promedio']}")

# Método get (evita error si no existe la clave)
print(f"Matrícula: {estudiante.get('matricula', 'No especificada')}")

# Modificar valores
estudiante["semestre"] = 4
print(f"\nSemestre actualizado: {estudiante['semestre']}")

# Agregar nuevas claves
estudiante["matricula"] = "A12345"
estudiante["materias"] = ["Cálculo", "Física", "Programación"]
print(f"Estudiante actualizado: {estudiante}")

# Eliminar claves
del estudiante["edad"]
matricula = estudiante.pop("matricula")
print(f"\nDespués de eliminar: {estudiante}")

# ============================================================================
# 4.8 MÉTODOS DE DICCIONARIOS
# ============================================================================

auto = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "año": 2022,
    "precio": 25000
}

print(f"\n--- MÉTODOS DE DICCIONARIOS ---")
print(f"Diccionario: {auto}")

# Obtener claves, valores e items
print(f"Claves: {list(auto.keys())}")
print(f"Valores: {list(auto.values())}")
print(f"Items: {list(auto.items())}")

# Iterar sobre diccionario
print(f"\nIteración:")
for clave, valor in auto.items():
    print(f"  {clave}: {valor}")

# Verificar existencia de clave
print(f"\n'marca' existe: {'marca' in auto}")
print(f"'color' existe: {'color' in auto}")

# Actualizar con otro diccionario
auto.update({"color": "rojo", "precio": 24000})
print(f"\nActualizado: {auto}")

# Diccionario por comprensión
cuadrados_dict = {x: x**2 for x in range(1, 6)}
print(f"\nCuadrados dict: {cuadrados_dict}")

# ============================================================================
# 4.9 CONJUNTOS (SETS)
# ============================================================================
"""
Los conjuntos son colecciones desordenadas de elementos únicos.
Útiles para operaciones matemáticas de conjuntos.
"""

print(f"\n" + "="*50)
print("CONJUNTOS")
print("="*50)

# Crear conjuntos
set_vacio = set()
numeros = {1, 2, 3, 4, 5}
letras = set("programacion")  # Desde string

print(f"Números: {numeros}")
print(f"Letras únicas: {letras}")

# Agregar y eliminar
numeros.add(6)
numeros.add(3)  # No agrega duplicado
print(f"\nDespués de add(6) y add(3): {numeros}")

numeros.discard(4)  # No da error si no existe
print(f"Después de discard(4): {numeros}")

# Operaciones de conjuntos
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(f"\n--- OPERACIONES DE CONJUNTOS ---")
print(f"A = {A}")
print(f"B = {B}")

print(f"\nUnión (A | B): {A | B}")
print(f"Intersección (A & B): {A & B}")
print(f"Diferencia (A - B): {A - B}")
print(f"Diferencia simétrica (A ^ B): {A ^ B}")

# Verificaciones
print(f"\n3 está en A: {3 in A}")
print(f"A es subconjunto de B: {A.issubset(B)}")
print(f"A y B son disjuntos: {A.isdisjoint(B)}")

# Conjunto por comprensión
pares = {x for x in range(10) if x % 2 == 0}
print(f"\nPares: {pares}")

# ============================================================================
# 4.10 FROZENSET (CONJUNTO INMUTABLE)
# ============================================================================

conjunto_inmutable = frozenset([1, 2, 3, 4, 5])
print(f"\nFrozenset: {conjunto_inmutable}")
# conjunto_inmutable.add(6)  # ERROR!

# ============================================================================
# 4.11 CUÁNDO USAR CADA ESTRUCTURA
# ============================================================================
"""
LISTAS:
- Colección ordenada que puede cambiar
- Acceso por índice
- Permite duplicados
- Ejemplo: lista de calificaciones

TUPLAS:
- Colección ordenada que NO cambia
- Datos constantes
- Más eficiente en memoria
- Ejemplo: coordenadas (x, y)

DICCIONARIOS:
- Pares clave-valor
- Acceso rápido por clave
- Ejemplo: datos de un estudiante

CONJUNTOS:
- Elementos únicos
- Operaciones matemáticas
- Búsqueda rápida de pertenencia
- Ejemplo: palabras únicas en un texto
"""

# ============================================================================
# 4.12 APLICACIÓN EN INGENIERÍA
# ============================================================================

print("\n" + "="*50)
print("APLICACIÓN EN INGENIERÍA")
print("="*50)

# Sistema de sensores (diccionario de diccionarios)
sensores = {
    "sensor_1": {"tipo": "temperatura", "valor": 25.5, "unidad": "°C"},
    "sensor_2": {"tipo": "humedad", "valor": 65, "unidad": "%"},
    "sensor_3": {"tipo": "presion", "valor": 1013.25, "unidad": "hPa"}
}

print("\n--- LECTURAS DE SENSORES ---")
for id_sensor, datos in sensores.items():
    print(f"{id_sensor}: {datos['valor']} {datos['unidad']} ({datos['tipo']})")

# Matriz de resistencias (lista de listas)
matriz_resistencias = [
    [100, 220, 330],
    [470, 560, 680],
    [820, 1000, 1200]
]

print("\n--- MATRIZ DE RESISTENCIAS (Ω) ---")
for fila in matriz_resistencias:
    print(fila)

# Registro de mediciones (lista de tuplas)
mediciones = [
    (0, 0.0),
    (1, 2.5),
    (2, 5.0),
    (3, 7.3),
    (4, 9.8)
]

print("\n--- MEDICIONES ---")
print("Tiempo(s) | Voltaje(V)")
for tiempo, voltaje in mediciones:
    print(f"    {tiempo}     |    {voltaje}")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:

1. LISTAS: [1, 2, 3]
   - Mutables, ordenadas
   - Métodos: append, insert, remove, pop, sort

2. TUPLAS: (1, 2, 3)
   - Inmutables, ordenadas
   - Desempaquetado de valores

3. DICCIONARIOS: {"clave": "valor"}
   - Pares clave-valor
   - Métodos: keys, values, items, get

4. CONJUNTOS: {1, 2, 3}
   - Elementos únicos
   - Operaciones: unión, intersección, diferencia

5. COMPRENSIONES:
   - Lista: [x for x in range(10)]
   - Dict: {x: x**2 for x in range(5)}
   - Set: {x for x in range(10)}

PRÓXIMO MÓDULO: Programación Orientada a Objetos
"""
