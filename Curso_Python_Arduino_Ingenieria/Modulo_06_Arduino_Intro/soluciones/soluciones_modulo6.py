"""
================================================================================
MÓDULO 6: INTRODUCCIÓN A ARDUINO CON PYTHON
SOLUCIONES COMPLETAS DE EJERCICIOS
================================================================================
Universidad - Ingeniería 1er Año
================================================================================
"""

import random
import time
from datetime import datetime
from typing import Optional, List, Dict
import threading

# ============================================================================
# SOLUCIÓN EJERCICIO 1: SIMULADOR DE COMUNICACIÓN SERIAL
# ============================================================================
print("="*60)
print("EJERCICIO 1: SIMULADOR DE COMUNICACIÓN SERIAL")
print("="*60)

class SimuladorArduino:
    """Simula comportamiento básico de Arduino para pruebas sin hardware."""

    def __init__(self):
        self.led_estado = False
        self.temperatura = 25.0
        self.humedad = 60.0
        self.conectado = True
        self.buffer_entrada = []
        self.buffer_salida = []

    def enviar(self, comando: str) -> str:
        """Procesa un comando y retorna respuesta."""
        comando = comando.strip().upper()

        if comando == 'H':
            self.led_estado = True
            return "LED:ON"
        elif comando == 'L':
            self.led_estado = False
            return "LED:OFF"
        elif comando == 'T':
            # Simular variación de temperatura
            self.temperatura += random.uniform(-0.5, 0.5)
            return f"TEMP:{self.temperatura:.1f}"
        elif comando == 'H':
            self.humedad += random.uniform(-2, 2)
            self.humedad = max(0, min(100, self.humedad))
            return f"HUM:{self.humedad:.1f}"
        elif comando == 'S':
            return f"STATUS:LED={'ON' if self.led_estado else 'OFF'},TEMP:{self.temperatura:.1f}"
        elif comando == 'PING':
            return "PONG"
        else:
            return f"ERROR:UNKNOWN_CMD:{comando}"

    def recibir(self) -> Optional[str]:
        """Retorna datos del buffer de salida."""
        if self.buffer_salida:
            return self.buffer_salida.pop(0)
        return None

    def leer_sensor_analogico(self, pin: int) -> int:
        """Simula lectura de sensor analógico (0-1023)."""
        if pin == 0:  # Temperatura
            return int((self.temperatura / 50) * 1023)
        elif pin == 1:  # Luz
            return random.randint(0, 1023)
        else:
            return random.randint(0, 1023)

    def escribir_digital(self, pin: int, valor: bool):
        """Simula escritura digital."""
        print(f"  Pin {pin}: {'HIGH' if valor else 'LOW'}")

    def escribir_pwm(self, pin: int, valor: int):
        """Simula escritura PWM (0-255)."""
        print(f"  Pin {pin} PWM: {valor} ({valor/255*100:.0f}%)")


# Demo
arduino_sim = SimuladorArduino()
print("\nPruebas del simulador:")
print(f"  Enviar 'H': {arduino_sim.enviar('H')}")
print(f"  Enviar 'T': {arduino_sim.enviar('T')}")
print(f"  Enviar 'S': {arduino_sim.enviar('S')}")
print(f"  Enviar 'L': {arduino_sim.enviar('L')}")
print(f"  Sensor A0: {arduino_sim.leer_sensor_analogico(0)}")


# ============================================================================
# SOLUCIÓN EJERCICIO 2: CLASE SERIAL MEJORADA
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 2: CLASE SERIAL MEJORADA")
print("="*60)

class ArduinoSerialMejorado:
    """Clase mejorada para comunicación serial con Arduino."""

    def __init__(self, puerto: str = None, baudrate: int = 9600):
        self.puerto = puerto
        self.baudrate = baudrate
        self.conexion = None
        self.conectado = False
        self.intentos_reconexion = 3
        self.timeout = 1

    @staticmethod
    def listar_puertos() -> List[str]:
        """Lista todos los puertos COM disponibles."""
        puertos = []
        try:
            import serial.tools.list_ports
            for puerto in serial.tools.list_ports.comports():
                puertos.append({
                    'puerto': puerto.device,
                    'descripcion': puerto.description,
                    'fabricante': puerto.manufacturer
                })
        except ImportError:
            # Simular puertos si no está instalado pyserial
            puertos = [
                {'puerto': 'COM3', 'descripcion': 'Arduino UNO (Simulado)', 'fabricante': 'Arduino'},
                {'puerto': 'COM4', 'descripcion': 'USB-SERIAL CH340 (Simulado)', 'fabricante': 'CH340'}
            ]
        return puertos

    def auto_conectar(self) -> bool:
        """Intenta conectar automáticamente al primer Arduino encontrado."""
        puertos = self.listar_puertos()

        for p in puertos:
            if 'arduino' in p['descripcion'].lower() or 'ch340' in p['descripcion'].lower():
                self.puerto = p['puerto']
                print(f"Arduino detectado en {self.puerto}")
                return self.conectar()

        print("No se detectó Arduino automáticamente")
        return False

    def conectar(self) -> bool:
        """Establece conexión con manejo de errores robusto."""
        if not self.puerto:
            print("Error: Puerto no especificado")
            return False

        for intento in range(self.intentos_reconexion):
            try:
                # Simulación de conexión
                print(f"Conectando a {self.puerto}... (intento {intento + 1})")
                time.sleep(0.5)

                # En un sistema real:
                # import serial
                # self.conexion = serial.Serial(self.puerto, self.baudrate, timeout=self.timeout)
                # time.sleep(2)  # Esperar reinicio de Arduino

                self.conectado = True
                print(f"Conectado exitosamente a {self.puerto}")
                return True

            except Exception as e:
                print(f"Error en intento {intento + 1}: {e}")
                time.sleep(1)

        print("No se pudo establecer conexión")
        return False

    def reconectar(self) -> bool:
        """Intenta reconectar si se pierde la conexión."""
        print("Intentando reconexión...")
        self.desconectar()
        return self.conectar()

    def desconectar(self):
        """Cierra la conexión de forma segura."""
        if self.conexion:
            try:
                self.conexion.close()
            except:
                pass
        self.conectado = False
        print("Desconectado")

    def enviar(self, mensaje: str) -> bool:
        """Envía mensaje con verificación de conexión."""
        if not self.conectado:
            if not self.reconectar():
                return False

        try:
            # En sistema real: self.conexion.write(mensaje.encode())
            print(f"  → Enviado: {mensaje}")
            return True
        except Exception as e:
            print(f"Error al enviar: {e}")
            self.conectado = False
            return False

    def recibir(self, timeout: float = 1.0) -> Optional[str]:
        """Recibe datos con timeout."""
        if not self.conectado:
            return None

        try:
            # En sistema real:
            # self.conexion.timeout = timeout
            # return self.conexion.readline().decode('utf-8').strip()

            # Simulación
            return f"RESP:{random.randint(0, 100)}"
        except Exception as e:
            print(f"Error al recibir: {e}")
            return None


# Demo
print("\nPuertos disponibles:")
for p in ArduinoSerialMejorado.listar_puertos():
    print(f"  {p['puerto']}: {p['descripcion']}")

arduino = ArduinoSerialMejorado()
arduino.auto_conectar()


# ============================================================================
# SOLUCIÓN EJERCICIO 3: MONITOR SERIAL
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 3: MONITOR SERIAL")
print("="*60)

def monitor_serial_simulado(duracion: int = 5):
    """
    Monitor serial simulado.
    En sistema real recibiría de puerto COM.
    """
    print("\n--- MONITOR SERIAL (Simulado) ---")
    print("Mostrando datos durante", duracion, "segundos...")
    print("─" * 50)

    inicio = time.time()
    contador = 0

    while time.time() - inicio < duracion:
        # Simular recepción de datos
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        datos_simulados = [
            f"TEMP:{random.uniform(20, 30):.1f}",
            f"HUM:{random.uniform(40, 70):.0f}",
            f"LUZ:{random.randint(0, 100)}",
            f"STATUS:OK"
        ]

        dato = random.choice(datos_simulados)
        print(f"[{timestamp}] ← {dato}")

        contador += 1
        time.sleep(0.5)

    print("─" * 50)
    print(f"Total de mensajes recibidos: {contador}")


# Demo (reducido para no demorar)
monitor_serial_simulado(2)


# ============================================================================
# SOLUCIÓN EJERCICIO 4: CONTROL DE SEMÁFORO
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 4: CONTROL DE SEMÁFORO")
print("="*60)

class Semaforo:
    """Sistema de control de semáforo con 3 LEDs."""

    # Pines de Arduino (simulados)
    PIN_ROJO = 11
    PIN_AMARILLO = 10
    PIN_VERDE = 9

    def __init__(self):
        self.estados = {'rojo': False, 'amarillo': False, 'verde': False}
        self.activo = False
        self.modo = 'manual'  # manual, auto, emergencia

    def _apagar_todos(self):
        """Apaga todos los LEDs."""
        for color in self.estados:
            self.estados[color] = False

    def _encender(self, color: str):
        """Enciende un LED específico y apaga los demás."""
        self._apagar_todos()
        if color in self.estados:
            self.estados[color] = True
        self._mostrar()

    def _mostrar(self):
        """Muestra el estado actual del semáforo."""
        r = '🔴' if self.estados['rojo'] else '⚫'
        a = '🟡' if self.estados['amarillo'] else '⚫'
        v = '🟢' if self.estados['verde'] else '⚫'
        print(f"  Semáforo: {r} {a} {v}")

    def rojo(self):
        """Activa luz roja."""
        self._encender('rojo')
        print("    → ALTO")

    def amarillo(self):
        """Activa luz amarilla."""
        self._encender('amarillo')
        print("    → PRECAUCIÓN")

    def verde(self):
        """Activa luz verde."""
        self._encender('verde')
        print("    → AVANCE")

    def ciclo_automatico(self, repeticiones: int = 1):
        """Ejecuta ciclo automático del semáforo."""
        print("\n  Modo: AUTOMÁTICO")
        self.modo = 'auto'

        for i in range(repeticiones):
            print(f"\n  Ciclo {i + 1}:")

            self.verde()
            time.sleep(0.5)  # Reducido para demo

            self.amarillo()
            time.sleep(0.3)

            self.rojo()
            time.sleep(0.5)

    def emergencia(self, duracion: int = 3):
        """Modo emergencia: parpadeo de todos los LEDs."""
        print("\n  ⚠️ MODO EMERGENCIA ⚠️")
        self.modo = 'emergencia'

        for _ in range(duracion):
            # Encender todos
            for color in self.estados:
                self.estados[color] = True
            self._mostrar()
            time.sleep(0.3)

            # Apagar todos
            self._apagar_todos()
            self._mostrar()
            time.sleep(0.3)

        print("  Emergencia finalizada")

    def apagar(self):
        """Apaga el semáforo."""
        self._apagar_todos()
        self._mostrar()
        print("  Semáforo apagado")


# Demo
semaforo = Semaforo()
print("\nPrueba manual:")
semaforo.rojo()
semaforo.amarillo()
semaforo.verde()

print("\nPrueba automática:")
semaforo.ciclo_automatico(1)

print("\nPrueba emergencia:")
semaforo.emergencia(2)
semaforo.apagar()


# ============================================================================
# SOLUCIÓN EJERCICIO 5: LECTURA DE POTENCIÓMETRO
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 5: LECTURA DE POTENCIÓMETRO CON LEDs")
print("="*60)

class SistemaIndicadorNivel:
    """Sistema que indica nivel con LEDs según valor del potenciómetro."""

    def __init__(self):
        self.leds = [False, False, False, False]  # 4 LEDs
        self.valor_actual = 0
        self.umbrales = [25, 50, 75, 100]

    def leer_potenciometro(self) -> int:
        """Lee el valor del potenciómetro (simulado)."""
        # Simular cambio gradual
        cambio = random.randint(-10, 10)
        self.valor_actual = max(0, min(100, self.valor_actual + cambio))
        return self.valor_actual

    def actualizar_leds(self, porcentaje: int):
        """Actualiza los LEDs según el porcentaje."""
        self.leds = [False, False, False, False]

        if porcentaje <= 25:
            self.leds[0] = True
        elif porcentaje <= 50:
            self.leds[1] = True
        elif porcentaje <= 75:
            self.leds[2] = True
        else:
            self.leds[3] = True

    def mostrar_estado(self, porcentaje: int):
        """Muestra el estado visual del sistema."""
        self.actualizar_leds(porcentaje)

        # Crear barra visual
        barra = '█' * (porcentaje // 5) + '░' * (20 - porcentaje // 5)

        # Mostrar LEDs
        leds_visual = ""
        for i, led in enumerate(self.leds):
            if led:
                colores = ['🟢', '🟡', '🟠', '🔴']
                leds_visual += colores[i]
            else:
                leds_visual += '⚫'

        print(f"  Valor: {porcentaje:3d}% |{barra}| LEDs: {leds_visual}")

    def monitorear(self, lecturas: int = 10):
        """Monitorea el potenciómetro por N lecturas."""
        print("\n  Monitoreando potenciómetro...")
        print("  " + "─" * 50)

        for _ in range(lecturas):
            valor = self.leer_potenciometro()
            self.mostrar_estado(valor)
            time.sleep(0.2)

        print("  " + "─" * 50)


# Demo
sistema = SistemaIndicadorNivel()
sistema.valor_actual = 50  # Valor inicial
sistema.monitorear(8)


# ============================================================================
# SOLUCIÓN EJERCICIO 6: SISTEMA DE ALARMA
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 6: SISTEMA DE ALARMA")
print("="*60)

class SistemaAlarma:
    """Sistema de alarma con sensor de movimiento."""

    def __init__(self):
        self.estado = 'DESARMADO'  # DESARMADO, ARMADO, ALARMA
        self.sensor_pir = False
        self.led_estado = False
        self.buzzer = False
        self.codigo_correcto = "1234"
        self.intentos_fallidos = 0
        self.max_intentos = 3
        self.historial = []

    def _registrar_evento(self, evento: str):
        """Registra un evento en el historial."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.historial.append(f"[{timestamp}] {evento}")

    def armar(self, codigo: str) -> bool:
        """Arma el sistema con código."""
        if codigo == self.codigo_correcto:
            self.estado = 'ARMADO'
            self.led_estado = True
            self.intentos_fallidos = 0
            self._registrar_evento("Sistema ARMADO")
            print("  🔒 Sistema ARMADO")
            return True
        else:
            self.intentos_fallidos += 1
            self._registrar_evento(f"Intento fallido de armar ({self.intentos_fallidos})")
            print(f"  ❌ Código incorrecto ({self.intentos_fallidos}/{self.max_intentos})")
            return False

    def desarmar(self, codigo: str) -> bool:
        """Desarma el sistema con código."""
        if codigo == self.codigo_correcto:
            self.estado = 'DESARMADO'
            self.led_estado = False
            self.buzzer = False
            self.intentos_fallidos = 0
            self._registrar_evento("Sistema DESARMADO")
            print("  🔓 Sistema DESARMADO")
            return True
        else:
            self.intentos_fallidos += 1
            self._registrar_evento(f"Intento fallido de desarmar ({self.intentos_fallidos})")
            print(f"  ❌ Código incorrecto ({self.intentos_fallidos}/{self.max_intentos})")

            if self.intentos_fallidos >= self.max_intentos:
                self._activar_alarma("Demasiados intentos fallidos")
            return False

    def verificar_sensores(self):
        """Verifica el estado de los sensores."""
        if self.estado == 'ARMADO':
            # Simular detección aleatoria
            if random.random() < 0.3:  # 30% probabilidad
                self.sensor_pir = True
                self._activar_alarma("Movimiento detectado")
            else:
                self.sensor_pir = False

    def _activar_alarma(self, motivo: str):
        """Activa la alarma."""
        self.estado = 'ALARMA'
        self.buzzer = True
        self._registrar_evento(f"¡ALARMA! - {motivo}")
        print(f"  🚨 ¡¡ALARMA!! - {motivo}")

    def reset(self):
        """Resetea el sistema (requiere código maestro)."""
        self.estado = 'DESARMADO'
        self.buzzer = False
        self.led_estado = False
        self.intentos_fallidos = 0
        self._registrar_evento("Sistema RESETEADO")
        print("  🔄 Sistema RESETEADO")

    def mostrar_estado(self):
        """Muestra el estado actual del sistema."""
        estados_emoji = {
            'DESARMADO': '🔓',
            'ARMADO': '🔒',
            'ALARMA': '🚨'
        }

        print(f"\n  Estado: {estados_emoji[self.estado]} {self.estado}")
        print(f"  LED: {'🟢 ON' if self.led_estado else '⚫ OFF'}")
        print(f"  Buzzer: {'🔊 ON' if self.buzzer else '🔇 OFF'}")
        print(f"  Sensor PIR: {'⚠️ ACTIVO' if self.sensor_pir else '✓ Sin movimiento'}")

    def mostrar_historial(self):
        """Muestra el historial de eventos."""
        print("\n  📋 Historial de eventos:")
        for evento in self.historial[-10:]:  # Últimos 10 eventos
            print(f"    {evento}")


# Demo
alarma = SistemaAlarma()
alarma.mostrar_estado()

print("\nIntento de armar con código correcto:")
alarma.armar("1234")
alarma.mostrar_estado()

print("\nVerificando sensores (puede detectar movimiento):")
for _ in range(3):
    alarma.verificar_sensores()
    time.sleep(0.3)

print("\nDesarmando sistema:")
alarma.desarmar("1234")
alarma.mostrar_estado()

alarma.mostrar_historial()


# ============================================================================
# SOLUCIÓN EJERCICIO 7: CONTROL PWM DESDE TECLADO
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 7: CONTROL PWM (Simulación)")
print("="*60)

class ControladorPWM:
    """Controlador de brillo con PWM."""

    def __init__(self, pin: int = 9):
        self.pin = pin
        self.valor = 0  # 0-255
        self.paso = 25  # Incremento por paso

    def aumentar(self):
        """Aumenta el brillo."""
        self.valor = min(255, self.valor + self.paso)
        self._actualizar()

    def disminuir(self):
        """Disminuye el brillo."""
        self.valor = max(0, self.valor - self.paso)
        self._actualizar()

    def establecer(self, porcentaje: int):
        """Establece brillo por porcentaje (0-100)."""
        self.valor = int(porcentaje * 255 / 100)
        self._actualizar()

    def _actualizar(self):
        """Actualiza el LED y muestra barra de progreso."""
        porcentaje = self.valor * 100 // 255
        barra = '█' * (porcentaje // 5) + '░' * (20 - porcentaje // 5)
        brillo = '🔆' if porcentaje > 50 else ('🔅' if porcentaje > 0 else '⚫')

        print(f"  {brillo} PWM: {self.valor:3d} ({porcentaje:3d}%) |{barra}|")

    def demo_transicion(self):
        """Demuestra transición de brillo."""
        print("\n  Transición de brillo:")

        # Subir
        print("  ↗️ Aumentando:")
        for i in range(0, 101, 20):
            self.establecer(i)
            time.sleep(0.2)

        # Bajar
        print("  ↘️ Disminuyendo:")
        for i in range(100, -1, -20):
            self.establecer(i)
            time.sleep(0.2)


# Demo
pwm = ControladorPWM()
pwm.demo_transicion()


# ============================================================================
# SOLUCIÓN EJERCICIO 8: DATALOGGER DE TEMPERATURA
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 8: DATALOGGER DE TEMPERATURA")
print("="*60)

class DataLoggerTemperatura:
    """Sistema de registro de temperatura con análisis."""

    def __init__(self, archivo: str = "temperatura_log.csv"):
        self.archivo = archivo
        self.datos: List[Dict] = []
        self.umbral_alto = 30.0
        self.umbral_bajo = 15.0
        self.cambio_brusco = 5.0  # °C

    def leer_temperatura(self) -> float:
        """Lee temperatura del sensor (simulado)."""
        hora = datetime.now().hour
        # Simular patrón diario de temperatura
        base = 22 + 8 * (1 - abs(hora - 14) / 14)
        return round(base + random.uniform(-2, 2), 1)

    def registrar(self) -> Dict:
        """Registra una nueva lectura."""
        temperatura = self.leer_temperatura()
        timestamp = datetime.now()

        # Determinar estado
        if temperatura > self.umbral_alto:
            estado = "ALTA"
        elif temperatura < self.umbral_bajo:
            estado = "BAJA"
        else:
            estado = "NORMAL"

        # Detectar cambio brusco
        alerta_cambio = False
        if self.datos:
            cambio = abs(temperatura - self.datos[-1]['temperatura'])
            if cambio > self.cambio_brusco:
                alerta_cambio = True
                print(f"  ⚠️ ALERTA: Cambio brusco de {cambio:.1f}°C")

        registro = {
            'timestamp': timestamp,
            'temperatura': temperatura,
            'estado': estado,
            'alerta_cambio': alerta_cambio
        }

        self.datos.append(registro)

        # Mostrar alerta si está fuera de rango
        if estado != "NORMAL":
            print(f"  ⚠️ Temperatura {estado}: {temperatura}°C")

        return registro

    def estadisticas(self) -> Dict:
        """Calcula estadísticas de los datos."""
        if not self.datos:
            return {}

        temps = [d['temperatura'] for d in self.datos]

        return {
            'total_lecturas': len(temps),
            'minima': min(temps),
            'maxima': max(temps),
            'promedio': sum(temps) / len(temps),
            'alertas_altas': sum(1 for d in self.datos if d['estado'] == 'ALTA'),
            'alertas_bajas': sum(1 for d in self.datos if d['estado'] == 'BAJA'),
            'cambios_bruscos': sum(1 for d in self.datos if d['alerta_cambio'])
        }

    def guardar_csv(self):
        """Guarda los datos en archivo CSV."""
        print(f"\n  Guardando en {self.archivo}...")

        with open(self.archivo, 'w') as f:
            f.write("timestamp,temperatura,estado,alerta_cambio\n")
            for d in self.datos:
                f.write(f"{d['timestamp'].isoformat()},{d['temperatura']},{d['estado']},{d['alerta_cambio']}\n")

        print(f"  ✓ {len(self.datos)} registros guardados")

    def mostrar_grafico_texto(self):
        """Muestra un gráfico simple en texto."""
        if not self.datos:
            return

        print("\n  📊 Gráfico de temperatura:")
        print("  " + "─" * 52)

        for d in self.datos[-10:]:  # Últimas 10 lecturas
            temp = d['temperatura']
            hora = d['timestamp'].strftime("%H:%M:%S")
            # Normalizar a 0-40 grados
            pos = int((temp - 10) * 50 / 30)
            pos = max(0, min(50, pos))

            linea = " " * pos + "●"
            print(f"  {hora} |{linea}")

        print("  " + "─" * 52)
        print("           10°C" + " " * 15 + "25°C" + " " * 15 + "40°C")

    def reporte(self):
        """Genera reporte completo."""
        stats = self.estadisticas()

        print("\n  " + "═" * 50)
        print("           📋 REPORTE DE TEMPERATURA")
        print("  " + "═" * 50)
        print(f"  Total de lecturas:    {stats['total_lecturas']}")
        print(f"  Temperatura mínima:   {stats['minima']:.1f}°C")
        print(f"  Temperatura máxima:   {stats['maxima']:.1f}°C")
        print(f"  Temperatura promedio: {stats['promedio']:.1f}°C")
        print(f"  ─" * 25)
        print(f"  Alertas de temp. alta:  {stats['alertas_altas']}")
        print(f"  Alertas de temp. baja:  {stats['alertas_bajas']}")
        print(f"  Cambios bruscos:        {stats['cambios_bruscos']}")
        print("  " + "═" * 50)


# Demo
logger = DataLoggerTemperatura()

print("\n  Registrando temperaturas...")
for i in range(15):
    registro = logger.registrar()
    print(f"  [{i+1:2d}] {registro['timestamp'].strftime('%H:%M:%S')} - {registro['temperatura']:.1f}°C ({registro['estado']})")
    time.sleep(0.1)

logger.mostrar_grafico_texto()
logger.reporte()


# ============================================================================
# SOLUCIÓN EJERCICIO 12: CONTROL PID SIMPLE
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 12: CONTROL PID")
print("="*60)

class ControladorPID:
    """Controlador PID para sistemas de control."""

    def __init__(self, kp: float = 2.0, ki: float = 0.5, kd: float = 0.1):
        self.kp = kp  # Ganancia proporcional
        self.ki = ki  # Ganancia integral
        self.kd = kd  # Ganancia derivativa

        self.integral = 0.0
        self.error_anterior = 0.0
        self.salida_min = 0.0
        self.salida_max = 100.0

    def calcular(self, setpoint: float, valor_actual: float, dt: float = 1.0) -> float:
        """
        Calcula la salida del controlador PID.

        Args:
            setpoint: Valor deseado
            valor_actual: Valor medido actual
            dt: Intervalo de tiempo

        Returns:
            Salida del controlador (0-100%)
        """
        error = setpoint - valor_actual

        # Término proporcional
        P = self.kp * error

        # Término integral (con anti-windup)
        self.integral += error * dt
        self.integral = max(-50, min(50, self.integral))  # Limitar integral
        I = self.ki * self.integral

        # Término derivativo
        derivada = (error - self.error_anterior) / dt if dt > 0 else 0
        D = self.kd * derivada

        self.error_anterior = error

        # Calcular salida total
        salida = P + I + D

        # Limitar salida
        salida = max(self.salida_min, min(self.salida_max, salida))

        return salida

    def reset(self):
        """Reinicia el controlador."""
        self.integral = 0.0
        self.error_anterior = 0.0


class SimuladorTermico:
    """Simula un sistema térmico para probar el PID."""

    def __init__(self, temperatura_inicial: float = 20.0):
        self.temperatura = temperatura_inicial
        self.temperatura_ambiente = 20.0
        self.capacidad_termica = 100.0  # Inercia del sistema
        self.potencia_calentador = 50.0  # °C que puede subir a 100% PWM
        self.perdida_termica = 0.1  # Coeficiente de pérdida

    def actualizar(self, pwm: float, dt: float = 1.0) -> float:
        """
        Actualiza la temperatura del sistema.

        Args:
            pwm: Potencia del calentador (0-100%)
            dt: Intervalo de tiempo

        Returns:
            Nueva temperatura
        """
        # Calor generado por el calentador
        calor_entrada = (pwm / 100.0) * self.potencia_calentador * dt / self.capacidad_termica

        # Pérdida de calor al ambiente
        calor_perdido = self.perdida_termica * (self.temperatura - self.temperatura_ambiente) * dt

        # Actualizar temperatura
        self.temperatura += calor_entrada - calor_perdido

        # Añadir un poco de ruido
        self.temperatura += random.uniform(-0.1, 0.1)

        return self.temperatura


def simular_control_temperatura():
    """Simula el control PID de temperatura."""
    pid = ControladorPID(kp=5.0, ki=0.5, kd=1.0)
    sistema = SimuladorTermico(temperatura_inicial=20.0)

    setpoint = 35.0  # Temperatura objetivo
    dt = 0.1  # Intervalo de tiempo

    print(f"\n  Setpoint: {setpoint}°C")
    print(f"  Temperatura inicial: {sistema.temperatura:.1f}°C")
    print("\n  Simulación de control:")
    print("  " + "─" * 60)

    historial = []

    for i in range(30):
        # Calcular salida PID
        pwm = pid.calcular(setpoint, sistema.temperatura, dt)

        # Actualizar sistema
        temp_nueva = sistema.actualizar(pwm, dt)

        historial.append((sistema.temperatura, pwm))

        # Mostrar estado cada 5 iteraciones
        if i % 3 == 0:
            error = setpoint - sistema.temperatura
            barra_temp = int((sistema.temperatura - 15) * 2)
            barra_temp = max(0, min(40, barra_temp))

            print(f"  t={i*dt:4.1f}s | T={sistema.temperatura:5.1f}°C | "
                  f"PWM={pwm:5.1f}% | Error={error:+5.1f}°C | "
                  f"{'█' * barra_temp}")

        time.sleep(0.05)

    print("  " + "─" * 60)
    print(f"\n  Temperatura final: {sistema.temperatura:.1f}°C")
    print(f"  Error final: {setpoint - sistema.temperatura:+.2f}°C")


simular_control_temperatura()


# ============================================================================
# SOLUCIÓN EJERCICIO 11: SISTEMA DE SENSORES (Ingeniería)
# ============================================================================
print("\n" + "="*60)
print("EJERCICIO 11: SISTEMA DE MONITOREO DE SENSORES")
print("="*60)

from abc import ABC, abstractmethod

class Sensor(ABC):
    """Clase base abstracta para sensores."""

    _contador_id = 0

    def __init__(self, ubicacion: str):
        Sensor._contador_id += 1
        self.id = f"SENSOR_{Sensor._contador_id:03d}"
        self.ubicacion = ubicacion
        self.activo = True
        self.ultimo_valor = None
        self.ultima_lectura = None

    @abstractmethod
    def leer_valor(self) -> float:
        """Lee el valor del sensor."""
        pass

    @abstractmethod
    def unidad(self) -> str:
        """Retorna la unidad de medida."""
        pass

    def encender(self):
        self.activo = True

    def apagar(self):
        self.activo = False

    def leer(self) -> Optional[float]:
        """Lee el sensor si está activo."""
        if not self.activo:
            return None

        self.ultimo_valor = self.leer_valor()
        self.ultima_lectura = datetime.now()
        return self.ultimo_valor


class SensorTemperatura(Sensor):
    """Sensor de temperatura."""

    def __init__(self, ubicacion: str, rango_min: float = 15.0, rango_max: float = 35.0):
        super().__init__(ubicacion)
        self.tipo = "TEMPERATURA"
        self.rango_min = rango_min
        self.rango_max = rango_max
        self._temperatura_base = random.uniform(rango_min, rango_max)

    def leer_valor(self) -> float:
        self._temperatura_base += random.uniform(-0.5, 0.5)
        self._temperatura_base = max(self.rango_min - 5, min(self.rango_max + 5, self._temperatura_base))
        return round(self._temperatura_base, 1)

    def unidad(self) -> str:
        return "°C"

    def esta_en_rango(self) -> bool:
        if self.ultimo_valor is None:
            return True
        return self.rango_min <= self.ultimo_valor <= self.rango_max


class SensorHumedad(Sensor):
    """Sensor de humedad."""

    def __init__(self, ubicacion: str, rango_min: float = 30.0, rango_max: float = 70.0):
        super().__init__(ubicacion)
        self.tipo = "HUMEDAD"
        self.rango_min = rango_min
        self.rango_max = rango_max
        self._humedad_base = random.uniform(40, 60)

    def leer_valor(self) -> float:
        self._humedad_base += random.uniform(-2, 2)
        self._humedad_base = max(0, min(100, self._humedad_base))
        return round(self._humedad_base, 1)

    def unidad(self) -> str:
        return "%"

    def esta_en_rango(self) -> bool:
        if self.ultimo_valor is None:
            return True
        return self.rango_min <= self.ultimo_valor <= self.rango_max


class SensorPresion(Sensor):
    """Sensor de presión atmosférica."""

    def __init__(self, ubicacion: str):
        super().__init__(ubicacion)
        self.tipo = "PRESION"
        self.rango_min = 990.0
        self.rango_max = 1030.0
        self._presion_base = 1013.25

    def leer_valor(self) -> float:
        self._presion_base += random.uniform(-1, 1)
        return round(self._presion_base, 2)

    def unidad(self) -> str:
        return "hPa"

    def esta_en_rango(self) -> bool:
        if self.ultimo_valor is None:
            return True
        return self.rango_min <= self.ultimo_valor <= self.rango_max


class SistemaMonitoreo:
    """Sistema central de monitoreo de sensores."""

    def __init__(self, nombre: str = "Sistema Principal"):
        self.nombre = nombre
        self.sensores: List[Sensor] = []
        self.alertas: List[Dict] = []

    def agregar_sensor(self, sensor: Sensor):
        """Agrega un sensor al sistema."""
        self.sensores.append(sensor)
        print(f"  ✓ Sensor agregado: {sensor.id} ({sensor.tipo}) en {sensor.ubicacion}")

    def remover_sensor(self, sensor_id: str) -> bool:
        """Remueve un sensor del sistema."""
        for sensor in self.sensores:
            if sensor.id == sensor_id:
                self.sensores.remove(sensor)
                return True
        return False

    def leer_todos(self) -> Dict[str, float]:
        """Lee todos los sensores activos."""
        lecturas = {}
        for sensor in self.sensores:
            if sensor.activo:
                valor = sensor.leer()
                lecturas[sensor.id] = {
                    'tipo': sensor.tipo,
                    'valor': valor,
                    'unidad': sensor.unidad(),
                    'ubicacion': sensor.ubicacion
                }
        return lecturas

    def verificar_alertas(self) -> List[Dict]:
        """Verifica y genera alertas."""
        nuevas_alertas = []

        for sensor in self.sensores:
            if sensor.activo and sensor.ultimo_valor is not None:
                if hasattr(sensor, 'esta_en_rango') and not sensor.esta_en_rango():
                    alerta = {
                        'timestamp': datetime.now(),
                        'sensor_id': sensor.id,
                        'tipo': sensor.tipo,
                        'valor': sensor.ultimo_valor,
                        'ubicacion': sensor.ubicacion,
                        'mensaje': f"Valor fuera de rango: {sensor.ultimo_valor}{sensor.unidad()}"
                    }
                    nuevas_alertas.append(alerta)
                    self.alertas.append(alerta)

        return nuevas_alertas

    def dashboard(self):
        """Muestra un dashboard del sistema."""
        lecturas = self.leer_todos()

        print("\n  " + "═" * 60)
        print(f"           📡 {self.nombre.upper()}")
        print("  " + "═" * 60)
        print(f"  {'Sensor':<12} {'Tipo':<12} {'Valor':<12} {'Ubicación'}")
        print("  " + "─" * 60)

        for sensor_id, datos in lecturas.items():
            estado = "✓" if datos['valor'] is not None else "✗"
            valor_str = f"{datos['valor']}{datos['unidad']}" if datos['valor'] else "N/A"
            print(f"  {estado} {sensor_id:<10} {datos['tipo']:<12} {valor_str:<12} {datos['ubicacion']}")

        # Verificar alertas
        alertas = self.verificar_alertas()
        if alertas:
            print("\n  ⚠️ ALERTAS:")
            for alerta in alertas:
                print(f"    - {alerta['sensor_id']}: {alerta['mensaje']}")

        print("  " + "═" * 60)


# Demo
sistema = SistemaMonitoreo("Centro de Control")

# Agregar sensores
sistema.agregar_sensor(SensorTemperatura("Sala Principal"))
sistema.agregar_sensor(SensorTemperatura("Exterior"))
sistema.agregar_sensor(SensorHumedad("Sala Principal"))
sistema.agregar_sensor(SensorPresion("Estación Meteo"))

# Mostrar dashboard
sistema.dashboard()


# ============================================================================
# FIN DE SOLUCIONES
# ============================================================================

print("\n" + "="*60)
print("¡TODAS LAS SOLUCIONES DEL MÓDULO 6 COMPLETADAS!")
print("="*60)
print("""
Resumen de ejercicios resueltos:
1. ✓ Simulador de Comunicación Serial
2. ✓ Clase Serial Mejorada
3. ✓ Monitor Serial
4. ✓ Control de Semáforo
5. ✓ Lectura de Potenciómetro con LEDs
6. ✓ Sistema de Alarma
7. ✓ Control PWM
8. ✓ DataLogger de Temperatura
11. ✓ Sistema de Monitoreo de Sensores
12. ✓ Control PID

Los ejercicios 9-10 y 13-15 son proyectos avanzados
que se desarrollan en el Módulo 7.
""")
