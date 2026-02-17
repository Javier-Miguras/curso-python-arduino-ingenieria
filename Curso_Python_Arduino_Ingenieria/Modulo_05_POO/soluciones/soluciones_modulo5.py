"""
================================================================================
MÓDULO 5: PROGRAMACIÓN ORIENTADA A OBJETOS
SOLUCIONES DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

import math
import random
from abc import ABC, abstractmethod

# ============================================================================
# SOLUCIÓN EJERCICIO 1: CLASE BÁSICA - LIBRO
# ============================================================================
print("="*50)
print("EJERCICIO 1: CLASE LIBRO")
print("="*50)

class Libro:
    def __init__(self, titulo, autor, paginas, precio):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.precio = precio

    def mostrar_info(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print(f"Precio: ${self.precio:.2f}")

    def aplicar_descuento(self, porcentaje):
        self.precio *= (1 - porcentaje / 100)

libro1 = Libro("Python para Todos", "Charles Severance", 270, 350)
libro1.mostrar_info()
libro1.aplicar_descuento(10)
print(f"Precio con descuento: ${libro1.precio:.2f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 2: CLASE RECTÁNGULO
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 2: CLASE RECTÁNGULO")
print("="*50)

class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def es_cuadrado(self):
        return self.base == self.altura

    def __str__(self):
        return f"Rectángulo({self.base} x {self.altura})"

    def __eq__(self, otro):
        return self.base == otro.base and self.altura == otro.altura

r1 = Rectangulo(5, 3)
r2 = Rectangulo(5, 5)
print(f"{r1} - Área: {r1.area()}, Perímetro: {r1.perimetro()}")
print(f"{r2} - Es cuadrado: {r2.es_cuadrado()}")

# ============================================================================
# SOLUCIÓN EJERCICIO 3: CUENTA BANCARIA MEJORADA
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 3: CUENTA BANCARIA")
print("="*50)

class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo_inicial=0):
        self.__titular = titular
        self.__numero_cuenta = numero_cuenta
        self.__saldo = saldo_inicial
        self.__historial = []

    @property
    def saldo(self):
        return self.__saldo

    @property
    def titular(self):
        return self.__titular

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            self.__historial.append(("DEPÓSITO", cantidad, self.__saldo))
            return True
        return False

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            self.__historial.append(("RETIRO", cantidad, self.__saldo))
            return True
        return False

    def mostrar_historial(self):
        print(f"\nHistorial de {self.__titular}:")
        for tipo, cantidad, saldo in self.__historial:
            print(f"  {tipo}: ${cantidad:.2f} → Saldo: ${saldo:.2f}")

cuenta = CuentaBancaria("Juan Pérez", "001-2345", 1000)
cuenta.depositar(500)
cuenta.retirar(200)
cuenta.mostrar_historial()
print(f"Saldo actual: ${cuenta.saldo}")

# ============================================================================
# SOLUCIÓN EJERCICIO 4: HERENCIA - VEHÍCULOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 4: VEHÍCULOS")
print("="*50)

class Vehiculo:
    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.encendido = False

    def arrancar(self):
        self.encendido = True
        print(f"{self.marca} {self.modelo} arrancado")

    def detener(self):
        self.encendido = False
        print(f"{self.marca} {self.modelo} detenido")

    def mostrar_info(self):
        print(f"{self.marca} {self.modelo} ({self.anio})")

class Auto(Vehiculo):
    def __init__(self, marca, modelo, anio, num_puertas):
        super().__init__(marca, modelo, anio)
        self.num_puertas = num_puertas

    def mostrar_info(self):
        super().mostrar_info()
        print(f"  Puertas: {self.num_puertas}")

class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, anio, cilindrada):
        super().__init__(marca, modelo, anio)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        super().mostrar_info()
        print(f"  Cilindrada: {self.cilindrada}cc")

class Camion(Vehiculo):
    def __init__(self, marca, modelo, anio, capacidad_carga):
        super().__init__(marca, modelo, anio)
        self.capacidad_carga = capacidad_carga

    def mostrar_info(self):
        super().mostrar_info()
        print(f"  Capacidad: {self.capacidad_carga} toneladas")

    def calcular_peaje(self, distancia):
        return distancia * 0.5 * self.capacidad_carga

auto = Auto("Toyota", "Corolla", 2022, 4)
moto = Motocicleta("Honda", "CBR600", 2021, 600)
camion = Camion("Volvo", "FH16", 2020, 25)

auto.mostrar_info()
moto.mostrar_info()
camion.mostrar_info()
print(f"  Peaje 100km: ${camion.calcular_peaje(100):.2f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 5: POLIMORFISMO - EMPLEADOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 5: EMPLEADOS")
print("="*50)

class Empleado(ABC):
    def __init__(self, nombre, id_empleado, salario_base):
        self.nombre = nombre
        self.id = id_empleado
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self):
        pass

class EmpleadoTiempoCompleto(Empleado):
    def calcular_salario(self):
        return self.salario_base * 1.10

class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, id_empleado, pago_por_hora, horas_trabajadas):
        super().__init__(nombre, id_empleado, 0)
        self.pago_por_hora = pago_por_hora
        self.horas_trabajadas = horas_trabajadas

    def calcular_salario(self):
        return self.pago_por_hora * self.horas_trabajadas

class Gerente(EmpleadoTiempoCompleto):
    def __init__(self, nombre, id_empleado, salario_base, bono_gerencial):
        super().__init__(nombre, id_empleado, salario_base)
        self.bono_gerencial = bono_gerencial

    def calcular_salario(self):
        return super().calcular_salario() + self.bono_gerencial

empleados = [
    EmpleadoTiempoCompleto("Ana", "E001", 15000),
    EmpleadoPorHoras("Carlos", "E002", 100, 160),
    Gerente("María", "E003", 25000, 5000)
]

total_nomina = 0
print("\nNómina:")
for emp in empleados:
    salario = emp.calcular_salario()
    total_nomina += salario
    print(f"  {emp.nombre}: ${salario:,.2f}")

print(f"\nTotal nómina: ${total_nomina:,.2f}")

# ============================================================================
# SOLUCIÓN EJERCICIO 6: NÚMEROS COMPLEJOS
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 6: NÚMEROS COMPLEJOS")
print("="*50)

class NumeroComplejo:
    def __init__(self, real, imaginario):
        self.real = real
        self.imaginario = imaginario

    def __add__(self, otro):
        return NumeroComplejo(self.real + otro.real, self.imaginario + otro.imaginario)

    def __sub__(self, otro):
        return NumeroComplejo(self.real - otro.real, self.imaginario - otro.imaginario)

    def __mul__(self, otro):
        real = self.real * otro.real - self.imaginario * otro.imaginario
        imag = self.real * otro.imaginario + self.imaginario * otro.real
        return NumeroComplejo(real, imag)

    def modulo(self):
        return math.sqrt(self.real**2 + self.imaginario**2)

    def conjugado(self):
        return NumeroComplejo(self.real, -self.imaginario)

    def __str__(self):
        if self.imaginario >= 0:
            return f"{self.real} + {self.imaginario}i"
        return f"{self.real} - {abs(self.imaginario)}i"

z1 = NumeroComplejo(3, 4)
z2 = NumeroComplejo(1, -2)

print(f"z1 = {z1}")
print(f"z2 = {z2}")
print(f"z1 + z2 = {z1 + z2}")
print(f"z1 - z2 = {z1 - z2}")
print(f"z1 * z2 = {z1 * z2}")
print(f"|z1| = {z1.modulo()}")
print(f"Conjugado de z1 = {z1.conjugado()}")

# ============================================================================
# SOLUCIÓN EJERCICIO 10: CLASE MATRIZ
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 10: MATRICES")
print("="*50)

class Matriz:
    def __init__(self, datos):
        self.datos = datos
        self.filas = len(datos)
        self.columnas = len(datos[0]) if datos else 0

    def __str__(self):
        resultado = ""
        for fila in self.datos:
            resultado += str(fila) + "\n"
        return resultado.strip()

    def __add__(self, otra):
        resultado = [[self.datos[i][j] + otra.datos[i][j]
                     for j in range(self.columnas)]
                    for i in range(self.filas)]
        return Matriz(resultado)

    def __mul__(self, escalar):
        resultado = [[elem * escalar for elem in fila] for fila in self.datos]
        return Matriz(resultado)

    def transponer(self):
        resultado = [[self.datos[j][i] for j in range(self.filas)]
                    for i in range(self.columnas)]
        return Matriz(resultado)

    def es_cuadrada(self):
        return self.filas == self.columnas

    def diagonal(self):
        if self.es_cuadrada():
            return [self.datos[i][i] for i in range(self.filas)]
        return None

    @classmethod
    def identidad(cls, n):
        datos = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        return cls(datos)

    @classmethod
    def ceros(cls, filas, columnas):
        datos = [[0 for _ in range(columnas)] for _ in range(filas)]
        return cls(datos)

    def determinante(self):
        if self.filas == 2 and self.columnas == 2:
            return self.datos[0][0] * self.datos[1][1] - self.datos[0][1] * self.datos[1][0]
        return None

m1 = Matriz([[1, 2], [3, 4]])
m2 = Matriz([[5, 6], [7, 8]])

print("Matriz 1:")
print(m1)
print("\nMatriz 2:")
print(m2)
print("\nSuma:")
print(m1 + m2)
print("\nM1 * 2:")
print(m1 * 2)
print(f"\nDeterminante M1: {m1.determinante()}")
print(f"Diagonal M1: {m1.diagonal()}")
print("\nMatriz Identidad 3x3:")
print(Matriz.identidad(3))

# ============================================================================
# SOLUCIÓN EJERCICIO 11: SISTEMA DE SENSORES
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 11: SISTEMA DE SENSORES")
print("="*50)

class Sensor(ABC):
    def __init__(self, id_sensor, ubicacion):
        self.id = id_sensor
        self.ubicacion = ubicacion
        self.activo = True

    @abstractmethod
    def leer_valor(self):
        pass

    def encender(self):
        self.activo = True

    def apagar(self):
        self.activo = False

class SensorTemperatura(Sensor):
    def leer_valor(self):
        return round(random.uniform(15, 35), 1)

    def esta_en_rango(self, minimo, maximo):
        valor = self.leer_valor()
        return minimo <= valor <= maximo

class SensorHumedad(Sensor):
    def leer_valor(self):
        return round(random.uniform(30, 90), 1)

    def esta_en_rango(self, minimo, maximo):
        valor = self.leer_valor()
        return minimo <= valor <= maximo

class SistemaMonitoreo:
    def __init__(self):
        self.sensores = []

    def agregar_sensor(self, sensor):
        self.sensores.append(sensor)

    def leer_todos(self):
        lecturas = {}
        for sensor in self.sensores:
            if sensor.activo:
                lecturas[sensor.id] = sensor.leer_valor()
        return lecturas

sistema = SistemaMonitoreo()
sistema.agregar_sensor(SensorTemperatura("TEMP_001", "Sala A"))
sistema.agregar_sensor(SensorHumedad("HUM_001", "Sala A"))

print("Lecturas del sistema:")
for id_sensor, valor in sistema.leer_todos().items():
    print(f"  {id_sensor}: {valor}")

# ============================================================================
# SOLUCIÓN EJERCICIO 12: CIRCUITO ELÉCTRICO OOP
# ============================================================================
print("\n" + "="*50)
print("EJERCICIO 12: CIRCUITO ELÉCTRICO")
print("="*50)

class Componente(ABC):
    def __init__(self, nombre, valor):
        self.nombre = nombre
        self.valor = valor

    @abstractmethod
    def impedancia(self, frecuencia):
        pass

class Resistencia(Componente):
    def __init__(self, valor):
        super().__init__("Resistencia", valor)

    def impedancia(self, frecuencia):
        return self.valor

class Capacitor(Componente):
    def __init__(self, valor):
        super().__init__("Capacitor", valor)

    def impedancia(self, frecuencia):
        if frecuencia == 0:
            return float('inf')
        return 1 / (2 * math.pi * frecuencia * self.valor)

class Inductor(Componente):
    def __init__(self, valor):
        super().__init__("Inductor", valor)

    def impedancia(self, frecuencia):
        return 2 * math.pi * frecuencia * self.valor

class CircuitoSerie:
    def __init__(self):
        self.componentes = []

    def agregar(self, componente):
        self.componentes.append(componente)

    def impedancia_total(self, frecuencia):
        return sum(c.impedancia(frecuencia) for c in self.componentes)

    def corriente(self, voltaje, frecuencia):
        z = self.impedancia_total(frecuencia)
        return voltaje / z if z > 0 else 0

circuito = CircuitoSerie()
circuito.agregar(Resistencia(1000))
circuito.agregar(Capacitor(1e-6))

print(f"Impedancia a 1kHz: {circuito.impedancia_total(1000):.2f} Ω")
print(f"Corriente (5V, 1kHz): {circuito.corriente(5, 1000)*1000:.4f} mA")

print("\n¡Todas las soluciones del Módulo 5 completadas!")
