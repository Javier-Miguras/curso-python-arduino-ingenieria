"""
================================================================================
MÓDULO 6: INTRODUCCIÓN A ARDUINO CON PYTHON
Lección 1: Comunicación Serial y PyFirmata
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

OBJETIVOS DE APRENDIZAJE:
- Comprender la comunicación serial
- Instalar y configurar PySerial y PyFirmata
- Controlar LEDs y leer sensores desde Python
- Crear interfaces gráficas para Arduino
- Graficar datos en tiempo real

================================================================================
"""

# ============================================================================
# 6.1 INTRODUCCIÓN A ARDUINO
# ============================================================================
"""
ARDUINO es una plataforma de hardware libre basada en microcontroladores.

COMPONENTES PRINCIPALES:
- Microcontrolador (ATmega328P en Arduino UNO)
- Pines digitales (0-13)
- Pines analógicos (A0-A5)
- Pines PWM (3, 5, 6, 9, 10, 11)
- Puerto USB para comunicación serial

¿POR QUÉ PYTHON + ARDUINO?
- Python para procesamiento de datos
- Arduino para interacción con hardware
- Comunicación serial entre ambos
- Interfaces gráficas desde Python
- Almacenamiento y análisis de datos
"""

# ============================================================================
# 6.2 INSTALACIÓN DE BIBLIOTECAS
# ============================================================================
"""
BIBLIOTECAS NECESARIAS:

1. PySerial - Comunicación serial
   pip install pyserial

2. PyFirmata - Protocolo Firmata para control directo
   pip install pyfirmata

3. Matplotlib - Gráficos (opcional)
   pip install matplotlib

4. Tkinter - Interfaces gráficas (incluido en Python)

CONFIGURACIÓN DE ARDUINO:
Para PySerial: Programa personalizado en Arduino
Para PyFirmata: Cargar StandardFirmata (Archivo > Ejemplos > Firmata > StandardFirmata)
"""

# ============================================================================
# 6.3 COMUNICACIÓN SERIAL CON PYSERIAL
# ============================================================================

import serial
import time

# Ejemplo de conexión (NO EJECUTAR SIN ARDUINO CONECTADO)
"""
# Abrir conexión serial
arduino = serial.Serial('COM3', 9600, timeout=1)  # Windows
# arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)  # Linux
# arduino = serial.Serial('/dev/tty.usbmodem1411', 9600, timeout=1)  # Mac

time.sleep(2)  # Esperar a que Arduino se reinicie

# Enviar datos
arduino.write(b'H')  # Enviar byte

# Recibir datos
data = arduino.readline().decode('utf-8').strip()
print(f"Recibido: {data}")

# Cerrar conexión
arduino.close()
"""

# ============================================================================
# 6.4 CÓDIGO ARDUINO PARA COMUNICACIÓN SERIAL
# ============================================================================
"""
CÓDIGO PARA ARDUINO (cargar desde Arduino IDE):

// Código Arduino: Control de LED por Serial
const int ledPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    char comando = Serial.read();

    if (comando == 'H') {
      digitalWrite(ledPin, HIGH);
      Serial.println("LED ON");
    }
    else if (comando == 'L') {
      digitalWrite(ledPin, LOW);
      Serial.println("LED OFF");
    }
  }
}
"""

# ============================================================================
# 6.5 CLASE PARA COMUNICACIÓN SERIAL
# ============================================================================

class ArduinoSerial:
    """Clase para comunicación serial con Arduino."""

    def __init__(self, puerto='COM3', baudrate=9600):
        """
        Inicializa la conexión serial.

        Args:
            puerto: Puerto COM (Windows) o /dev/ttyACM0 (Linux)
            baudrate: Velocidad de comunicación (9600 por defecto)
        """
        self.puerto = puerto
        self.baudrate = baudrate
        self.conexion = None

    def conectar(self):
        """Establece la conexión con Arduino."""
        try:
            self.conexion = serial.Serial(
                self.puerto,
                self.baudrate,
                timeout=1
            )
            time.sleep(2)  # Esperar reinicio de Arduino
            print(f"Conectado a {self.puerto}")
            return True
        except serial.SerialException as e:
            print(f"Error de conexión: {e}")
            return False

    def desconectar(self):
        """Cierra la conexión serial."""
        if self.conexion and self.conexion.is_open:
            self.conexion.close()
            print("Desconectado")

    def enviar(self, mensaje):
        """Envía un mensaje a Arduino."""
        if self.conexion and self.conexion.is_open:
            self.conexion.write(mensaje.encode())
            return True
        return False

    def recibir(self):
        """Recibe datos de Arduino."""
        if self.conexion and self.conexion.is_open:
            if self.conexion.in_waiting > 0:
                return self.conexion.readline().decode('utf-8').strip()
        return None

    def enviar_y_recibir(self, mensaje, espera=0.1):
        """Envía un mensaje y espera respuesta."""
        self.enviar(mensaje)
        time.sleep(espera)
        return self.recibir()


# Ejemplo de uso (comentado para no ejecutar sin Arduino)
"""
arduino = ArduinoSerial('COM3')
if arduino.conectar():
    # Encender LED
    arduino.enviar('H')
    respuesta = arduino.recibir()
    print(f"Respuesta: {respuesta}")

    time.sleep(2)

    # Apagar LED
    arduino.enviar('L')
    respuesta = arduino.recibir()
    print(f"Respuesta: {respuesta}")

    arduino.desconectar()
"""

# ============================================================================
# 6.6 PYFIRMATA - CONTROL DIRECTO
# ============================================================================
"""
PyFirmata permite controlar Arduino directamente desde Python
sin necesidad de escribir código Arduino.

REQUISITOS:
1. Cargar StandardFirmata en Arduino
   (Archivo > Ejemplos > Firmata > StandardFirmata)
2. Instalar pyfirmata: pip install pyfirmata
"""

# from pyfirmata import Arduino, util

class ArduinoFirmata:
    """Clase wrapper para PyFirmata."""

    def __init__(self, puerto='COM3'):
        """
        Inicializa conexión con Arduino usando Firmata.

        Args:
            puerto: Puerto COM del Arduino
        """
        self.puerto = puerto
        self.board = None
        self.it = None

    def conectar(self):
        """Conecta con Arduino."""
        try:
            from pyfirmata import Arduino, util
            self.board = Arduino(self.puerto)
            # Iniciar iterador para lecturas analógicas
            self.it = util.Iterator(self.board)
            self.it.start()
            print(f"Conectado a Arduino en {self.puerto}")
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False

    def desconectar(self):
        """Desconecta de Arduino."""
        if self.board:
            self.board.exit()
            print("Desconectado")

    # Control de pines digitales
    def escribir_digital(self, pin, valor):
        """Escribe en un pin digital (HIGH/LOW)."""
        if self.board:
            self.board.digital[pin].write(valor)

    def leer_digital(self, pin):
        """Lee un pin digital."""
        if self.board:
            self.board.digital[pin].mode = 0  # INPUT
            return self.board.digital[pin].read()
        return None

    # Control PWM
    def escribir_pwm(self, pin, valor):
        """
        Escribe valor PWM (0-1).

        Args:
            pin: Pin PWM (3, 5, 6, 9, 10, 11)
            valor: Valor entre 0.0 y 1.0
        """
        if self.board:
            self.board.digital[pin].mode = 3  # PWM
            self.board.digital[pin].write(valor)

    # Lectura analógica
    def configurar_analogico(self, pin):
        """Configura un pin analógico para lectura."""
        if self.board:
            self.board.analog[pin].enable_reporting()

    def leer_analogico(self, pin):
        """Lee un pin analógico (0-1)."""
        if self.board:
            return self.board.analog[pin].read()
        return None


# ============================================================================
# 6.7 EJEMPLOS PRÁCTICOS
# ============================================================================

print("="*50)
print("EJEMPLOS DE ARDUINO + PYTHON")
print("="*50)

# Ejemplo 1: Blink LED (simulación)
print("\n--- EJEMPLO 1: BLINK LED ---")
print("""
Código para hacer parpadear un LED:

from pyfirmata import Arduino
import time

board = Arduino('COM3')
led_pin = 13

while True:
    board.digital[led_pin].write(1)  # LED ON
    time.sleep(1)
    board.digital[led_pin].write(0)  # LED OFF
    time.sleep(1)
""")

# Ejemplo 2: Control de brillo con PWM
print("\n--- EJEMPLO 2: CONTROL PWM ---")
print("""
Control de brillo de LED con PWM:

from pyfirmata import Arduino
import time

board = Arduino('COM3')
led_pin = 9  # Pin PWM
board.digital[led_pin].mode = board.PWM

# Aumentar brillo gradualmente
for brillo in range(0, 101, 5):
    board.digital[led_pin].write(brillo / 100)
    time.sleep(0.1)
""")

# Ejemplo 3: Lectura de sensor
print("\n--- EJEMPLO 3: LECTURA DE SENSOR ---")
print("""
Lectura de sensor analógico (ej: LM35):

from pyfirmata import Arduino, util
import time

board = Arduino('COM3')
it = util.Iterator(board)
it.start()

# Configurar pin analógico
sensor = board.get_pin('a:0:i')  # Pin A0 como input

while True:
    valor = sensor.read()
    if valor is not None:
        # Convertir a temperatura (LM35: 10mV/°C)
        voltaje = valor * 5.0  # 0-5V
        temperatura = voltaje * 100  # °C
        print(f"Temperatura: {temperatura:.1f}°C")
    time.sleep(1)
""")

# ============================================================================
# 6.8 LECTURA Y GRAFICACIÓN DE DATOS
# ============================================================================

print("\n--- EJEMPLO 4: GRAFICAR DATOS ---")
print("""
Graficar datos del sensor en tiempo real:

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from pyfirmata import Arduino, util

board = Arduino('COM3')
it = util.Iterator(board)
it.start()
sensor = board.get_pin('a:0:i')

# Configurar gráfica
fig, ax = plt.subplots()
datos = []
max_puntos = 100

def actualizar(frame):
    valor = sensor.read()
    if valor is not None:
        datos.append(valor * 5)  # Convertir a voltaje
        if len(datos) > max_puntos:
            datos.pop(0)
        ax.clear()
        ax.plot(datos)
        ax.set_ylim(0, 5)
        ax.set_xlabel('Tiempo')
        ax.set_ylabel('Voltaje (V)')
        ax.set_title('Lectura del Sensor')

ani = FuncAnimation(fig, actualizar, interval=100)
plt.show()
""")

# ============================================================================
# 6.9 INTERFAZ GRÁFICA CON TKINTER
# ============================================================================

print("\n--- EJEMPLO 5: INTERFAZ GRÁFICA ---")

# Código de demostración (funciona sin Arduino)
import tkinter as tk
from tkinter import ttk


class InterfazArduinoDemo:
    """Interfaz gráfica de demostración para control de Arduino."""

    def __init__(self, root):
        self.root = root
        self.root.title("Control de Arduino - Demo")
        self.root.geometry("400x300")

        # Estado del LED simulado
        self.led_estado = False

        # Frame principal
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")

        # Título
        ttk.Label(main_frame, text="Control de Arduino",
                  font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        # Control de LED
        ttk.Label(main_frame, text="LED:").grid(row=1, column=0, sticky="e", pady=5)
        self.led_label = ttk.Label(main_frame, text="●", font=('Arial', 24), foreground="gray")
        self.led_label.grid(row=1, column=1, sticky="w")

        # Botones ON/OFF
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Button(btn_frame, text="ON", command=self.led_on, width=10).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="OFF", command=self.led_off, width=10).pack(side="left", padx=5)

        # Control PWM
        ttk.Label(main_frame, text="Brillo PWM:").grid(row=3, column=0, sticky="e", pady=5)
        self.pwm_var = tk.IntVar(value=0)
        self.pwm_scale = ttk.Scale(main_frame, from_=0, to=255,
                                   variable=self.pwm_var, command=self.actualizar_pwm)
        self.pwm_scale.grid(row=3, column=1, sticky="ew", pady=5)

        self.pwm_label = ttk.Label(main_frame, text="0")
        self.pwm_label.grid(row=4, column=1, sticky="w")

        # Lectura simulada de sensor
        ttk.Label(main_frame, text="Sensor (simulado):").grid(row=5, column=0, sticky="e", pady=5)
        self.sensor_label = ttk.Label(main_frame, text="0.00 V", font=('Arial', 12))
        self.sensor_label.grid(row=5, column=1, sticky="w")

        # Actualizar sensor periódicamente
        self.actualizar_sensor()

    def led_on(self):
        self.led_estado = True
        self.led_label.config(foreground="green")
        print("LED: ON")

    def led_off(self):
        self.led_estado = False
        self.led_label.config(foreground="gray")
        print("LED: OFF")

    def actualizar_pwm(self, valor):
        pwm = int(float(valor))
        self.pwm_label.config(text=str(pwm))
        # Aquí enviarías el valor PWM al Arduino
        print(f"PWM: {pwm}")

    def actualizar_sensor(self):
        import random
        # Simular lectura de sensor
        valor = random.uniform(0, 5)
        self.sensor_label.config(text=f"{valor:.2f} V")
        # Actualizar cada 500ms
        self.root.after(500, self.actualizar_sensor)


# Para ejecutar la demo:
# root = tk.Tk()
# app = InterfazArduinoDemo(root)
# root.mainloop()

print("Interfaz gráfica de demostración creada.")
print("Descomenta las últimas líneas para ejecutarla.")

# ============================================================================
# 6.10 CÓDIGO ARDUINO PARA MÚLTIPLES SENSORES
# ============================================================================

print("\n--- CÓDIGO ARDUINO: MÚLTIPLES SENSORES ---")
print("""
// Código Arduino para leer múltiples sensores y enviar por serial

const int sensorTemp = A0;   // LM35
const int sensorLuz = A1;    // Fotoresistencia
const int sensorPot = A2;    // Potenciómetro

void setup() {
  Serial.begin(9600);
}

void loop() {
  int temp = analogRead(sensorTemp);
  int luz = analogRead(sensorLuz);
  int pot = analogRead(sensorPot);

  // Enviar datos en formato CSV
  Serial.print(temp);
  Serial.print(",");
  Serial.print(luz);
  Serial.print(",");
  Serial.println(pot);

  delay(100);
}
""")

# ============================================================================
# 6.11 PROCESAMIENTO DE DATOS MÚLTIPLES
# ============================================================================

print("\n--- EJEMPLO: PROCESAR MÚLTIPLES SENSORES ---")
print("""
Código Python para procesar datos de múltiples sensores:

import serial
import time

arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

try:
    while True:
        linea = arduino.readline().decode('utf-8').strip()
        if linea:
            datos = linea.split(',')
            if len(datos) == 3:
                temp_raw = int(datos[0])
                luz_raw = int(datos[1])
                pot_raw = int(datos[2])

                # Conversiones
                temp_c = (temp_raw * 5.0 / 1024) * 100
                luz_pct = (luz_raw / 1024) * 100
                pot_pct = (pot_raw / 1024) * 100

                print(f"Temp: {temp_c:.1f}°C | Luz: {luz_pct:.0f}% | Pot: {pot_pct:.0f}%")

        time.sleep(0.1)
except KeyboardInterrupt:
    arduino.close()
    print("Programa terminado")
""")

# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
CONCEPTOS CLAVE:

1. COMUNICACIÓN SERIAL:
   - PySerial para enviar/recibir datos
   - Protocolo simple (bytes o strings)
   - Baudrate debe coincidir en ambos lados

2. PYFIRMATA:
   - Control directo sin código Arduino
   - Cargar StandardFirmata en Arduino
   - Pines digitales, analógicos y PWM

3. MÉTODOS DE CONTROL:
   - digital[pin].write(valor) - ON/OFF
   - digital[pin].write(valor) en modo PWM - 0.0 a 1.0
   - analog[pin].read() - Lectura 0.0 a 1.0

4. INTERFACES GRÁFICAS:
   - Tkinter para controles
   - Matplotlib para gráficas en tiempo real

5. PROCESAMIENTO DE DATOS:
   - Parsear datos CSV
   - Conversiones de unidades
   - Almacenamiento y análisis

PRÓXIMO MÓDULO: Proyectos Integrados Arduino-Python
"""
