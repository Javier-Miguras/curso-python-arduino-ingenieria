"""
================================================================================
MÓDULO 4: ESTRUCTURAS DE DATOS
SOLUCIONES DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# SOLUCIÓN EJERCICIO 1: OPERACIONES BÁSICAS CON LISTAS
# ============================================================================
print("="*50)
print("EJERCICIO 1: OPERACIONES CON LISTAS")
print("="*50)

numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]
print(f"Lista original: {numeros}")

print(f"1. Primero: {numeros[0]}, Último: {numeros[-1]}")
print(f"2. Índice 2 al 5: {numeros[2:6]}")
print(f"3. Invertida: {numeros[::-1]}")

numeros.append(10)
print(f"4. Después de append(10): {numeros}")

numeros.insert(0, 0)
print(f"5. Después de insert(0, 0): {numeros}")

numeros.remove(5)
print(f"6. Después de remove(5): {numeros}")

numeros.sort()
print(f"7. Ordenada: {numeros}")

print(f"8. Suma: {sum(numeros)}, Promedio: {sum(numeros)/len(numeros):.2f}")
print(f"   Máximo: {max(numeros)}, Mínimo: {min(numeros)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 4: MATRICES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 4: MATRICES")
print("="*50)

matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print("Matriz:")
for fila in matriz:
    print(f"  {fila}")

print("\nSuma por fila:")
for i, fila in enumerate(matriz):
    print(f"  Fila {i+1}: {sum(fila)}")

print("\nSuma por columna:")
for j in range(3):
    suma_col = sum(matriz[i][j] for i in range(3))
    print(f"  Columna {j+1}: {suma_col}")

diagonal = sum(matriz[i][i] for i in range(3))
print(f"\nDiagonal principal: {diagonal}")

transpuesta = [[matriz[j][i] for j in range(3)] for i in range(3)]
print("\nTranspuesta:")
for fila in transpuesta:
    print(f"  {fila}")

# ============================================================================
# SOLUCIÓN EJERCICIO 5: LISTAS POR COMPRENSIÓN
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 5: LISTAS POR COMPRENSIÓN")
print("="*50)

print(f"1. 1 al 20: {[x for x in range(1, 21)]}")
print(f"2. Pares: {[x for x in range(2, 21, 2)]}")
print(f"3. Cuadrados: {[x**2 for x in range(1, 11)]}")
print(f"4. Divisibles por 3: {[x for x in range(1, 51) if x % 3 == 0]}")

frase = "Python es un lenguaje de programacion"
print(f"5. Longitudes: {[len(p) for p in frase.split()]}")
print(f"6. Triple del índice: {[i*3 for i in range(10)]}")

# ============================================================================
# SOLUCIÓN EJERCICIO 6: AGENDA TELEFÓNICA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 6: AGENDA TELEFÓNICA")
print("="*50)

agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono
    print(f"Contacto '{nombre}' agregado")

def buscar_contacto(nombre):
    if nombre in agenda:
        print(f"{nombre}: {agenda[nombre]}")
    else:
        print(f"'{nombre}' no encontrado")

def modificar_contacto(nombre, nuevo_telefono):
    if nombre in agenda:
        agenda[nombre] = nuevo_telefono
        print(f"Teléfono de '{nombre}' actualizado")
    else:
        print(f"'{nombre}' no existe")

def eliminar_contacto(nombre):
    if nombre in agenda:
        del agenda[nombre]
        print(f"'{nombre}' eliminado")
    else:
        print(f"'{nombre}' no existe")

def mostrar_agenda():
    print("\n--- AGENDA ---")
    for nombre in sorted(agenda.keys()):
        print(f"  {nombre}: {agenda[nombre]}")

# Demostración
agregar_contacto("Ana", "555-1234")
agregar_contacto("Carlos", "555-5678")
agregar_contacto("Beto", "555-9999")
mostrar_agenda()
buscar_contacto("Ana")

# ============================================================================
# SOLUCIÓN EJERCICIO 7: CONTADOR DE PALABRAS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 7: CONTADOR DE PALABRAS")
print("="*50)

texto = """Python es un lenguaje de programación muy popular.
Python es fácil de aprender. Python es muy versátil.
La programación con Python es divertida."""

# Limpiar y contar
palabras = texto.lower().replace(".", "").replace(",", "").split()
contador = {}

for palabra in palabras:
    contador[palabra] = contador.get(palabra, 0) + 1

# Ordenar por frecuencia
ordenado = sorted(contador.items(), key=lambda x: x[1], reverse=True)

print("Top 5 palabras más frecuentes:")
for palabra, freq in ordenado[:5]:
    print(f"  '{palabra}': {freq} veces")

# ============================================================================
# SOLUCIÓN EJERCICIO 9: OPERACIONES CON CONJUNTOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 9: OPERACIONES CON CONJUNTOS")
print("="*50)

grupo_A = {"Ana", "Pedro", "Luis", "María", "Juan"}
grupo_B = {"María", "Carlos", "Ana", "Sofía", "Pedro"}

print(f"Grupo A: {grupo_A}")
print(f"Grupo B: {grupo_B}")

print(f"\n1. En ambos grupos: {grupo_A & grupo_B}")
print(f"2. Solo en A: {grupo_A - grupo_B}")
print(f"3. Solo en B: {grupo_B - grupo_A}")
print(f"4. Todos (sin repetir): {grupo_A | grupo_B}")
print(f"5. En uno pero no en ambos: {grupo_A ^ grupo_B}")

# ============================================================================
# SOLUCIÓN EJERCICIO 10: ELIMINAR DUPLICADOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 10: ELIMINAR DUPLICADOS")
print("="*50)

def eliminar_duplicados(lista):
    vistos = set()
    resultado = []
    for item in lista:
        if item not in vistos:
            vistos.add(item)
            resultado.append(item)
    return resultado

original = [1, 2, 3, 2, 1, 4, 5, 4, 3, 6]
print(f"Original: {original}")
print(f"Sin duplicados: {eliminar_duplicados(original)}")

# ============================================================================
# SOLUCIÓN EJERCICIO 11: CALIFICACIONES DE ESTUDIANTES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 11: CALIFICACIONES")
print("="*50)

estudiantes = {}

def agregar_estudiante(nombre, calificaciones):
    estudiantes[nombre] = calificaciones

def agregar_calificacion(nombre, calificacion):
    if nombre in estudiantes:
        estudiantes[nombre].append(calificacion)

def promedio_estudiante(nombre):
    if nombre in estudiantes and estudiantes[nombre]:
        return sum(estudiantes[nombre]) / len(estudiantes[nombre])
    return 0

def mostrar_ordenados():
    orden = sorted(estudiantes.items(), key=lambda x: sum(x[1])/len(x[1]) if x[1] else 0, reverse=True)
    print("\nEstudiantes ordenados por promedio:")
    for nombre, cals in orden:
        prom = sum(cals)/len(cals) if cals else 0
        print(f"  {nombre}: {prom:.2f}")

# Demostración
agregar_estudiante("Ana", [9.0, 8.5, 9.5])
agregar_estudiante("Carlos", [7.0, 8.0, 7.5])
agregar_estudiante("María", [10.0, 9.5, 9.0])
agregar_calificacion("Ana", 9.0)

mostrar_ordenados()

promedios = {n: sum(c)/len(c) for n, c in estudiantes.items()}
mejor = max(promedios, key=promedios.get)
peor = min(promedios, key=promedios.get)
print(f"\nMejor estudiante: {mejor} ({promedios[mejor]:.2f})")
print(f"Peor estudiante: {peor} ({promedios[peor]:.2f})")

# ============================================================================
# SOLUCIÓN EJERCICIO 15: BASE DE DATOS DE SENSORES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 15: SENSORES IoT")
print("="*50)

from datetime import datetime

sensores = {}

def registrar_sensor(id_sensor, tipo, ubicacion):
    sensores[id_sensor] = {
        "tipo": tipo,
        "ubicacion": ubicacion,
        "lecturas": []
    }
    print(f"Sensor '{id_sensor}' registrado")

def agregar_lectura(id_sensor, valor):
    if id_sensor in sensores:
        sensores[id_sensor]["lecturas"].append({
            "valor": valor,
            "timestamp": datetime.now().isoformat()
        })

def ultima_lectura(id_sensor):
    if id_sensor in sensores and sensores[id_sensor]["lecturas"]:
        return sensores[id_sensor]["lecturas"][-1]
    return None

def promedio_lecturas(id_sensor):
    if id_sensor in sensores and sensores[id_sensor]["lecturas"]:
        valores = [l["valor"] for l in sensores[id_sensor]["lecturas"]]
        return sum(valores) / len(valores)
    return 0

def sensores_por_tipo(tipo):
    return [id_s for id_s, datos in sensores.items() if datos["tipo"] == tipo]

# Demostración
registrar_sensor("TEMP_001", "temperatura", "Sala A")
registrar_sensor("HUM_001", "humedad", "Sala A")
registrar_sensor("TEMP_002", "temperatura", "Sala B")

for _ in range(5):
    agregar_lectura("TEMP_001", 25 + _ * 0.5)

print(f"\nÚltima lectura TEMP_001: {ultima_lectura('TEMP_001')}")
print(f"Promedio TEMP_001: {promedio_lecturas('TEMP_001'):.2f}")
print(f"Sensores de temperatura: {sensores_por_tipo('temperatura')}")

# ============================================================================
# SOLUCIÓN EJERCICIO 17: ANÁLISIS DE CIRCUITO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 17: ANÁLISIS DE CIRCUITO")
print("="*50)

componentes = [
    {"tipo": "resistencia", "valor": 100, "unidad": "Ω"},
    {"tipo": "resistencia", "valor": 220, "unidad": "Ω"},
    {"tipo": "capacitor", "valor": 10, "unidad": "µF"},
    {"tipo": "resistencia", "valor": 470, "unidad": "Ω"},
    {"tipo": "capacitor", "valor": 22, "unidad": "µF"},
    {"tipo": "inductor", "valor": 1, "unidad": "mH"}
]

# 1. Agrupar por tipo
agrupados = {}
for comp in componentes:
    tipo = comp["tipo"]
    if tipo not in agrupados:
        agrupados[tipo] = []
    agrupados[tipo].append(comp)

print("1. Componentes agrupados:")
for tipo, lista in agrupados.items():
    print(f"  {tipo}: {len(lista)} unidades")

# 2. Total resistencias en serie
resistencias = [c["valor"] for c in componentes if c["tipo"] == "resistencia"]
total_r = sum(resistencias)
print(f"\n2. Resistencia total (serie): {total_r} Ω")

# 3. Capacitor mayor
capacitores = [c for c in componentes if c["tipo"] == "capacitor"]
mayor_cap = max(capacitores, key=lambda x: x["valor"])
print(f"3. Mayor capacitor: {mayor_cap['valor']} {mayor_cap['unidad']}")

# 4. Contar por tipo
conteo = {}
for comp in componentes:
    tipo = comp["tipo"]
    conteo[tipo] = conteo.get(tipo, 0) + 1

print(f"4. Conteo por tipo: {conteo}")

# ============================================================================
# SOLUCIÓN EJERCICIO 18: COLA Y PILA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 18: PILA Y COLA")
print("="*50)

# PILA (LIFO)
class Pila:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

# COLA (FIFO)
class Cola:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def front(self):
        if not self.is_empty():
            return self.items[0]
        return None

    def is_empty(self):
        return len(self.items) == 0

# Demostración Pila
print("--- PILA ---")
pila = Pila()
pila.push(1)
pila.push(2)
pila.push(3)
print(f"Peek: {pila.peek()}")
print(f"Pop: {pila.pop()}")
print(f"Pop: {pila.pop()}")

# Demostración Cola
print("\n--- COLA ---")
cola = Cola()
cola.enqueue("A")
cola.enqueue("B")
cola.enqueue("C")
print(f"Front: {cola.front()}")
print(f"Dequeue: {cola.dequeue()}")
print(f"Dequeue: {cola.dequeue()}")

# ============================================================================
# SOLUCIÓN EJERCICIO 19: GRAFO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 19: GRAFO")
print("="*50)

grafo = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def agregar_nodo(nodo):
    if nodo not in grafo:
        grafo[nodo] = []

def agregar_arista(nodo1, nodo2):
    if nodo1 in grafo and nodo2 in grafo:
        if nodo2 not in grafo[nodo1]:
            grafo[nodo1].append(nodo2)
        if nodo1 not in grafo[nodo2]:
            grafo[nodo2].append(nodo1)

def vecinos(nodo):
    return grafo.get(nodo, [])

def hay_conexion(nodo1, nodo2):
    return nodo2 in grafo.get(nodo1, [])

def contar_aristas():
    total = sum(len(v) for v in grafo.values())
    return total // 2  # Cada arista se cuenta dos veces

print(f"Grafo: {grafo}")
print(f"Vecinos de B: {vecinos('B')}")
print(f"¿Conexión A-C? {hay_conexion('A', 'C')}")
print(f"¿Conexión A-D? {hay_conexion('A', 'D')}")
print(f"Total aristas: {contar_aristas()}")

# ============================================================================
# SOLUCIÓN EJERCICIO 20: SISTEMA DE ESTUDIANTES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 20: SISTEMA DE ESTUDIANTES")
print("="*50)

sistema = {}

def alta_estudiante(matricula, nombre, carrera, semestre):
    sistema[matricula] = {
        "nombre": nombre,
        "carrera": carrera,
        "semestre": semestre,
        "calificaciones": {},
        "certificaciones": set()
    }

def agregar_calif(matricula, materia, calificacion):
    if matricula in sistema:
        sistema[matricula]["calificaciones"][materia] = calificacion

def agregar_cert(matricula, certificacion):
    if matricula in sistema:
        sistema[matricula]["certificaciones"].add(certificacion)

def promedio_general(matricula):
    if matricula in sistema:
        cals = sistema[matricula]["calificaciones"].values()
        if cals:
            return sum(cals) / len(cals)
    return 0

def boleta(matricula):
    if matricula in sistema:
        est = sistema[matricula]
        print(f"\n{'='*40}")
        print(f"BOLETA DE {est['nombre']}")
        print(f"Matrícula: {matricula}")
        print(f"Carrera: {est['carrera']}")
        print(f"{'='*40}")
        for materia, cal in est["calificaciones"].items():
            print(f"  {materia}: {cal}")
        print(f"{'='*40}")
        print(f"Promedio: {promedio_general(matricula):.2f}")
        print(f"Certificaciones: {', '.join(est['certificaciones']) or 'Ninguna'}")

def buscar_por_carrera(carrera):
    return [m for m, d in sistema.items() if d["carrera"] == carrera]

def buscar_por_cert(cert):
    return [m for m, d in sistema.items() if cert in d["certificaciones"]]

# Demostración
alta_estudiante("A001", "Ana López", "Ingeniería en Sistemas", 3)
alta_estudiante("A002", "Carlos Ruiz", "Ingeniería en Sistemas", 4)
alta_estudiante("A003", "María García", "Ingeniería Civil", 2)

agregar_calif("A001", "Cálculo", 9.5)
agregar_calif("A001", "Física", 8.5)
agregar_calif("A001", "Programación", 10.0)

agregar_cert("A001", "Python Básico")
agregar_cert("A001", "Arduino")

boleta("A001")

print(f"\nEstudiantes de Ing. en Sistemas: {buscar_por_carrera('Ingeniería en Sistemas')}")
print(f"Estudiantes con cert. Arduino: {buscar_por_cert('Arduino')}")

print("\n¡Todas las soluciones del Módulo 4 completadas!")
