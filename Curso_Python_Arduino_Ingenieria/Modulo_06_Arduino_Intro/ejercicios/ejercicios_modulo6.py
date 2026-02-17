"""
================================================================================
MÓDULO 6: INTRODUCCIÓN A ARDUINO CON PYTHON
EJERCICIOS PRÁCTICOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================

NOTA: Algunos ejercicios requieren hardware Arduino.
Los que no tienen Arduino pueden simular las funciones.
================================================================================
"""

# ============================================================================
# EJERCICIO 1: SIMULADOR DE COMUNICACIÓN SERIAL
# Nivel: Básico (Sin hardware)
# ============================================================================
"""
Crea una clase SimuladorArduino que imite el comportamiento de Arduino:
- Método enviar(comando): Simula enviar un comando
- Método recibir(): Simula recibir respuesta
- Comandos: 'H' → "LED ON", 'L' → "LED OFF", 'T' → temperatura aleatoria
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 2: CLASE SERIAL MEJORADA
# Nivel: Básico
# ============================================================================
"""
Mejora la clase ArduinoSerial con:
- Método listar_puertos(): Lista puertos COM disponibles
- Método auto_conectar(): Intenta conectar automáticamente
- Manejo de excepciones robusto
- Reconexión automática si se pierde conexión
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 3: MONITOR SERIAL
# Nivel: Básico
# ============================================================================
"""
Crea una función monitor_serial(puerto, baudrate) que:
- Muestre todo lo que Arduino envía
- Permita enviar comandos al escribir
- Termine con 'salir'
- Muestre timestamp en cada mensaje

NOTA: Simular si no tienes Arduino.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 4: CONTROL DE SEMÁFORO
# Nivel: Intermedio
# ============================================================================
"""
Crea una clase Semaforo que controle 3 LEDs (rojo, amarillo, verde):
- Método iniciar(): Inicia el ciclo del semáforo
- Método detener(): Detiene el semáforo
- Método emergencia(): Todos parpadean
- Ciclo normal: Verde(5s) → Amarillo(2s) → Rojo(5s)

Simular con prints si no tienes Arduino.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 5: LECTURA DE POTENCIÓMETRO
# Nivel: Intermedio
# ============================================================================
"""
Crea un sistema que:
1. Lea un potenciómetro conectado a A0
2. Muestre el valor en porcentaje (0-100%)
3. Encienda LEDs según el rango:
   - 0-25%: LED 1
   - 26-50%: LED 2
   - 51-75%: LED 3
   - 76-100%: LED 4

Simular con valores aleatorios si no tienes Arduino.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 6: SISTEMA DE ALARMA
# Nivel: Intermedio
# ============================================================================
"""
Crea un sistema de alarma con:
- Sensor de movimiento (PIR) en pin digital
- LED de estado
- Buzzer para alarma
- Estados: ARMADO, DESARMADO, ALARMA
- Comandos: 'A' armar, 'D' desarmar, 'R' reset

Simular detecciones aleatorias si no tienes Arduino.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 7: CONTROL PWM DESDE TECLADO
# Nivel: Intermedio
# ============================================================================
"""
Crea un programa que controle el brillo de un LED con el teclado:
- Flecha arriba: Aumentar brillo
- Flecha abajo: Disminuir brillo
- Número 0-9: Establecer brillo (0=0%, 9=100%)
- Mostrar barra de progreso en consola

Usa la librería keyboard o similar.
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 8: DATALOGGER DE TEMPERATURA
# Nivel: Intermedio
# ============================================================================
"""
Crea un datalogger que:
1. Lea temperatura de un sensor (LM35 o simulado)
2. Guarde los datos en un archivo CSV con timestamp
3. Calcule estadísticas: min, max, promedio
4. Detecte cambios bruscos de temperatura
5. Genere alertas si supera umbrales

Estructura CSV: timestamp, temperatura, estado
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 9: INTERFAZ TKINTER PARA LED RGB
# Nivel: Intermedio
# ============================================================================
"""
Crea una interfaz gráfica para controlar un LED RGB:
- 3 sliders para R, G, B (0-255)
- Preview del color seleccionado
- Botones para colores predefinidos (rojo, verde, azul, blanco)
- Botón de apagado
- Modo arcoíris (ciclo automático de colores)
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 10: GRÁFICO EN TIEMPO REAL
# Nivel: Avanzado
# ============================================================================
"""
Crea un sistema de visualización en tiempo real:
- Usar matplotlib con FuncAnimation
- Graficar datos de un sensor (simulado o real)
- Mostrar múltiples canales si hay varios sensores
- Incluir estadísticas en el gráfico
- Permitir pausar/reanudar
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 11: PROTOCOLO DE COMUNICACIÓN
# Nivel: Avanzado
# ============================================================================
"""
Diseña e implementa un protocolo de comunicación:
- Formato de mensaje: <STX><CMD><DATA><CHK><ETX>
- STX: Byte de inicio (0x02)
- CMD: Comando (1 byte)
- DATA: Datos (variable)
- CHK: Checksum
- ETX: Byte de fin (0x03)

Implementa funciones para:
- Codificar mensaje
- Decodificar mensaje
- Validar checksum
- Enviar y recibir con reintentos
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 12: CONTROL PID SIMPLE
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Implementa un controlador PID básico:
- Clase ControladorPID con parámetros Kp, Ki, Kd
- Método calcular(setpoint, valor_actual)
- Aplicar a control de temperatura:
  - Leer temperatura (simulada)
  - Calcular salida PID
  - Ajustar PWM de calentador
- Graficar setpoint vs valor real
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 13: SERVIDOR DE DATOS
# Nivel: Avanzado
# ============================================================================
"""
Crea un servidor que exponga los datos del Arduino:
- Usar sockets o Flask
- Endpoints:
  - /sensor/<id>: Obtener lectura de sensor
  - /led/<pin>/<estado>: Controlar LED
  - /pwm/<pin>/<valor>: Controlar PWM
- Interfaz web simple para visualización
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 14: SISTEMA DOMÓTICO
# Nivel: Avanzado
# ============================================================================
"""
Crea un sistema domótico básico:
- Sensores: Temperatura, luz, movimiento
- Actuadores: LEDs, relés (simulados)
- Reglas automáticas:
  - Si oscurece → encender luz
  - Si temperatura > 28°C → encender ventilador
  - Si hay movimiento de noche → encender luz de pasillo
- Interfaz de configuración
- Registro de eventos
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# EJERCICIO 15: OSCILOSCOPIO SIMPLE
# Nivel: Avanzado (Ingeniería)
# ============================================================================
"""
Crea un osciloscopio simple:
- Leer señal analógica a alta velocidad
- Mostrar forma de onda en tiempo real
- Controles:
  - Escala de tiempo (ms/div)
  - Escala de voltaje (V/div)
  - Trigger (nivel y pendiente)
- Medir frecuencia y amplitud
"""

# TU CÓDIGO AQUÍ:




# ============================================================================
# SOLUCIONES DE EJEMPLO
# ============================================================================

print("="*50)
print("SOLUCIONES DE EJEMPLO")
print("="*50)

# Solución Ejercicio 1: Simulador de Arduino
import random
import time

class SimuladorArduino:
    """Simula comportamiento básico de Arduino."""

    def __init__(self):
        self.led_estado = False
        self.temperatura = 25.0

    def enviar(self, comando):
        """Procesa un comando."""
        if comando == 'H':
            self.led_estado = True
            return "LED ON"
        elif comando == 'L':
            self.led_estado = False
            return "LED OFF"
        elif comando == 'T':
            # Simular variación de temperatura
            self.temperatura += random.uniform(-1, 1)
            return f"TEMP:{self.temperatura:.1f}"
        else:
            return "UNKNOWN"

    def recibir(self):
        """Retorna estado actual."""
        return f"LED:{'ON' if self.led_estado else 'OFF'},TEMP:{self.temperatura:.1f}"


# Demo del simulador
print("\n--- Simulador Arduino ---")
arduino_sim = SimuladorArduino()
print(arduino_sim.enviar('H'))
print(arduino_sim.enviar('T'))
print(arduino_sim.enviar('L'))
print(arduino_sim.recibir())

# Solución Ejercicio 4: Semáforo (simulado)
class Semaforo:
    """Control de semáforo con 3 LEDs."""

    def __init__(self):
        self.estados = {'rojo': False, 'amarillo': False, 'verde': False}
        self.activo = False

    def _apagar_todos(self):
        for color in self.estados:
            self.estados[color] = False

    def _encender(self, color):
        self._apagar_todos()
        self.estados[color] = True
        self._mostrar_estado()

    def _mostrar_estado(self):
        simbolos = {
            'rojo': '🔴' if self.estados['rojo'] else '⚫',
            'amarillo': '🟡' if self.estados['amarillo'] else '⚫',
            'verde': '🟢' if self.estados['verde'] else '⚫'
        }
        print(f"  {simbolos['rojo']} {simbolos['amarillo']} {simbolos['verde']}")

    def ciclo(self):
        """Ejecuta un ciclo completo del semáforo."""
        print("\nVerde (5s)")
        self._encender('verde')
        time.sleep(1)  # Reducido para demo

        print("Amarillo (2s)")
        self._encender('amarillo')
        time.sleep(0.5)

        print("Rojo (5s)")
        self._encender('rojo')
        time.sleep(1)

    def emergencia(self):
        """Modo emergencia: parpadeo."""
        print("\n⚠️ EMERGENCIA ⚠️")
        for _ in range(3):
            for color in self.estados:
                self.estados[color] = True
            self._mostrar_estado()
            time.sleep(0.3)
            self._apagar_todos()
            self._mostrar_estado()
            time.sleep(0.3)


# Demo del semáforo
print("\n--- Semáforo ---")
semaforo = Semaforo()
semaforo.ciclo()
semaforo.emergencia()

# Solución Ejercicio 8: DataLogger
from datetime import datetime

class DataLogger:
    """Registrador de datos con análisis."""

    def __init__(self, archivo="datos.csv"):
        self.archivo = archivo
        self.datos = []
        self.umbral_alto = 30.0
        self.umbral_bajo = 10.0

    def registrar(self, temperatura):
        """Registra una lectura."""
        timestamp = datetime.now().isoformat()
        estado = "NORMAL"

        if temperatura > self.umbral_alto:
            estado = "ALERTA_ALTA"
        elif temperatura < self.umbral_bajo:
            estado = "ALERTA_BAJA"

        self.datos.append({
            'timestamp': timestamp,
            'temperatura': temperatura,
            'estado': estado
        })

        if estado != "NORMAL":
            print(f"⚠️ {estado}: {temperatura}°C")

        return estado

    def estadisticas(self):
        """Calcula estadísticas."""
        if not self.datos:
            return None

        temps = [d['temperatura'] for d in self.datos]
        return {
            'min': min(temps),
            'max': max(temps),
            'promedio': sum(temps) / len(temps),
            'lecturas': len(temps)
        }

    def guardar_csv(self):
        """Guarda datos en CSV."""
        with open(self.archivo, 'w') as f:
            f.write("timestamp,temperatura,estado\n")
            for d in self.datos:
                f.write(f"{d['timestamp']},{d['temperatura']},{d['estado']}\n")
        print(f"Datos guardados en {self.archivo}")


# Demo del DataLogger
print("\n--- DataLogger ---")
logger = DataLogger()
for _ in range(10):
    temp = random.uniform(5, 35)
    logger.registrar(temp)

stats = logger.estadisticas()
print(f"\nEstadísticas:")
print(f"  Min: {stats['min']:.1f}°C")
print(f"  Max: {stats['max']:.1f}°C")
print(f"  Promedio: {stats['promedio']:.1f}°C")

# Solución Ejercicio 12: Control PID
class ControladorPID:
    """Controlador PID simple."""

    def __init__(self, kp=1.0, ki=0.1, kd=0.05):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0
        self.error_anterior = 0

    def calcular(self, setpoint, valor_actual):
        """Calcula la salida del controlador."""
        error = setpoint - valor_actual

        # Término proporcional
        p = self.kp * error

        # Término integral
        self.integral += error
        i = self.ki * self.integral

        # Término derivativo
        derivada = error - self.error_anterior
        d = self.kd * derivada

        self.error_anterior = error

        # Salida total (limitada 0-100%)
        salida = p + i + d
        return max(0, min(100, salida))

    def reset(self):
        """Reinicia el controlador."""
        self.integral = 0
        self.error_anterior = 0


# Demo del PID
print("\n--- Control PID ---")
pid = ControladorPID(kp=2.0, ki=0.5, kd=0.1)
setpoint = 25.0
temperatura = 20.0

print(f"Setpoint: {setpoint}°C")
print("Simulación de control de temperatura:")

for i in range(10):
    salida = pid.calcular(setpoint, temperatura)
    # Simular efecto del calentador
    temperatura += salida * 0.05 - 0.3  # Calentamiento - pérdidas
    print(f"  T={temperatura:.1f}°C, PWM={salida:.0f}%")

print("\n¡Ejercicios del Módulo 6 completados!")
