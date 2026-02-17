"""
================================================================================
MÓDULO 5: PROGRAMACIÓN ORIENTADA A OBJETOS
EJERCICIOS PRÁCTICOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

# ============================================================================
# EJERCICIO 1: CLASE BÁSICA - LIBRO
# Nivel: Básico
# ============================================================================
"""
Crea una clase Libro con:
- Atributos: titulo, autor, paginas, precio
- Método: mostrar_info() que imprima todos los datos
- Método: aplicar_descuento(porcentaje) que reduzca el precio

Crea 3 instancias y muestra su información.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 2: CLASE RECTÁNGULO
# Nivel: Básico
# ============================================================================
"""
Crea una clase Rectangulo con:
- Atributos: base, altura
- Métodos: area(), perimetro(), es_cuadrado()
- Método __str__ que muestre "Rectángulo(base x altura)"

Implementa también __eq__ para comparar si dos rectángulos son iguales.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 3: CUENTA BANCARIA MEJORADA
# Nivel: Básico
# ============================================================================
"""
Crea una clase CuentaBancaria con:
- Atributos privados: __saldo, __titular, __numero_cuenta
- Métodos: depositar(), retirar(), consultar_saldo()
- Propiedad @property para saldo (solo lectura)
- Validaciones: no permitir saldo negativo ni retiros mayores al saldo
- Llevar un historial de transacciones (lista de tuplas)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 4: HERENCIA - VEHÍCULOS
# Nivel: Intermedio
# ============================================================================
"""
Crea una jerarquía de clases:

Vehiculo (clase base):
- Atributos: marca, modelo, año
- Métodos: arrancar(), detener(), mostrar_info()

Auto(Vehiculo):
- Atributos adicionales: num_puertas
- Sobrescribir mostrar_info()

Motocicleta(Vehiculo):
- Atributos adicionales: cilindrada
- Sobrescribir mostrar_info()

Camion(Vehiculo):
- Atributos adicionales: capacidad_carga (toneladas)
- Método adicional: calcular_peaje(distancia)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 5: POLIMORFISMO - EMPLEADOS
# Nivel: Intermedio
# ============================================================================
"""
Crea una jerarquía de empleados:

Empleado (clase base):
- Atributos: nombre, id, salario_base
- Método abstracto: calcular_salario()

EmpleadoTiempoCompleto(Empleado):
- Bono fijo del 10%
- calcular_salario() retorna salario_base * 1.10

EmpleadoPorHoras(Empleado):
- Atributos adicionales: horas_trabajadas, pago_por_hora
- calcular_salario() retorna horas_trabajadas * pago_por_hora

Gerente(EmpleadoTiempoCompleto):
- Atributo adicional: bono_gerencial
- calcular_salario() suma el bono gerencial

Crea una lista de empleados y calcula el total de nómina.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 6: CLASE COMPLEJA - NÚMEROS COMPLEJOS
# Nivel: Intermedio
# ============================================================================
"""
Crea una clase NumeroComplejo (sin usar complex de Python):
- Atributos: real, imaginario
- Métodos especiales: __add__, __sub__, __mul__
- Método: modulo() que calcule |z| = sqrt(real² + imag²)
- Método: conjugado() que retorne un nuevo número complejo
- Método __str__ que muestre "a + bi" o "a - bi" según corresponda
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 7: SISTEMA DE INVENTARIO
# Nivel: Intermedio
# ============================================================================
"""
Crea las siguientes clases:

Producto:
- Atributos: codigo, nombre, precio, cantidad
- Métodos: valor_total(), hay_stock()

Inventario:
- Lista de productos
- Métodos: agregar_producto(), eliminar_producto(), buscar_producto()
- Método: valor_total_inventario()
- Método: productos_bajo_stock(minimo)
- Método: reporte() que muestre todo el inventario
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 8: SISTEMA DE FIGURAS CON ÁREA Y PERÍMETRO
# Nivel: Intermedio
# ============================================================================
"""
Implementa un sistema completo de figuras geométricas:

FiguraGeometrica (clase abstracta):
- Métodos abstractos: area(), perimetro()
- Método: descripcion()

Implementar para:
- Cuadrado (lado)
- Rectangulo (base, altura)
- Triangulo (base, altura, lado1, lado2, lado3)
- Circulo (radio)
- Trapecio (base_mayor, base_menor, altura, lado1, lado2)

Crear una función que reciba una lista de figuras y calcule:
- Área total
- Perímetro total
- Figura de mayor área
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 9: HERENCIA MÚLTIPLE
# Nivel: Avanzado
# ============================================================================
"""
Implementa herencia múltiple:

Volador:
- Método: volar()

Nadador:
- Método: nadar()

Caminante:
- Método: caminar()

Pato(Volador, Nadador, Caminante):
- Método: hacer_cuac()

Pinguino(Nadador, Caminante):
- No puede volar

Aguila(Volador, Caminante):
- No puede nadar

Crea instancias y demuestra las capacidades de cada animal.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 10: CLASE MATRIZ
# Nivel: Avanzado
# ============================================================================
"""
Crea una clase Matriz con:
- Constructor que reciba una lista de listas
- Métodos especiales: __str__, __add__, __mul__ (por escalar)
- Métodos: transponer(), es_cuadrada(), diagonal()
- Método de clase: identidad(n) que cree matriz identidad
- Método de clase: ceros(filas, columnas)
- Método: determinante() (para matrices 2x2)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 11: SISTEMA DE SENSORES (Ingeniería)
# Nivel: Avanzado
# ============================================================================
"""
Simula un sistema de monitoreo con sensores:

Sensor (clase base):
- Atributos: id, ubicacion, activo
- Método abstracto: leer_valor()
- Método: encender(), apagar()

SensorTemperatura(Sensor):
- Simula lecturas entre 15-35°C
- Método: esta_en_rango(min, max)

SensorHumedad(Sensor):
- Simula lecturas entre 30-90%
- Método: esta_en_rango(min, max)

SensorPresion(Sensor):
- Simula lecturas entre 980-1050 hPa
- Método: esta_en_rango(min, max)

SistemaMonitoreo:
- Lista de sensores
- Método: agregar_sensor(), remover_sensor()
- Método: leer_todos() que lea todos los sensores activos
- Método: alertas() que detecte valores fuera de rango
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 12: CIRCUITO ELÉCTRICO OOP
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Modela un circuito eléctrico con POO:

Componente (clase abstracta):
- Atributos: nombre, valor
- Método abstracto: impedancia(frecuencia)

Resistencia(Componente):
- impedancia = R (no depende de frecuencia)

Capacitor(Componente):
- impedancia = 1/(j*w*C) donde w = 2*pi*f
- Retornar módulo de la impedancia

Inductor(Componente):
- impedancia = j*w*L
- Retornar módulo de la impedancia

CircuitoSerie:
- Lista de componentes
- Método: impedancia_total(frecuencia)
- Método: corriente(voltaje, frecuencia)

CircuitoParalelo:
- Lista de componentes
- Método: impedancia_total(frecuencia)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 13: DECORADORES EN CLASES
# Nivel: Avanzado
# ============================================================================
"""
Crea una clase Cronometro que use decoradores:

- @staticmethod: metodo para formatear tiempo
- @classmethod: metodo para crear desde string "HH:MM:SS"
- @property: para horas, minutos, segundos
- Método __add__ para sumar dos cronómetros
- Método __sub__ para restar (nunca negativo)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 14: PATRÓN SINGLETON
# Nivel: Avanzado
# ============================================================================
"""
Implementa el patrón Singleton para una clase ConfiguracionSistema:
- Solo puede existir una instancia
- Atributos: idioma, tema, volumen, notificaciones
- Métodos para modificar cada configuración
- Método para mostrar configuración actual
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 15: SISTEMA DE UNIVERSIDAD COMPLETO
# Nivel: Avanzado
# ============================================================================
"""
Crea un sistema universitario completo:

Persona (base):
- nombre, edad, id

Estudiante(Persona):
- matricula, carrera, semestre
- materias_inscritas (diccionario materia: calificacion)
- Métodos: inscribir_materia(), agregar_calificacion(), promedio()

Profesor(Persona):
- numero_empleado, departamento, materias_impartidas
- Métodos: asignar_materia(), calificar_estudiante()

Materia:
- codigo, nombre, creditos, profesor
- lista_estudiantes

Universidad:
- nombre, estudiantes, profesores, materias
- Métodos: inscribir_estudiante(), contratar_profesor(), crear_materia()
- Método: generar_reporte_general()
"""

# TU CÓDIGO AQUÍ:




print("\n¡Felicitaciones por completar los ejercicios del Módulo 5!")
