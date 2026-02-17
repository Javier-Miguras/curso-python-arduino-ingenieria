"""
================================================================================
MÓDULO 7: PROYECTOS INTEGRADOS ARDUINO-PYTHON
================================================================================
Universidad - Ingeniería 1er Año
Curso: Programación con Python y Arduino
================================================================================

Este módulo presenta proyectos completos que integran todos los conceptos
aprendidos: POO, estructuras de datos, funciones, y comunicación Arduino-Python.

PROYECTOS INCLUIDOS:
1. Estación Meteorológica
2. Sistema de Control de Acceso
3. Monitor de Energía
4. Brazo Robótico Controlado
5. Sistema de Riego Automatizado

================================================================================
"""

# ============================================================================
# PROYECTO 1: ESTACIÓN METEOROLÓGICA
# ============================================================================
"""
DESCRIPCIÓN:
Sistema que recopila datos de temperatura, humedad y presión,
los procesa, almacena y visualiza en tiempo real.

COMPONENTES ARDUINO:
- DHT22 (Temperatura y Humedad)
- BMP180 (Presión atmosférica)
- LCD 16x2
- RTC DS3231 (Reloj)

FUNCIONALIDADES:
- Lectura periódica de sensores
- Almacenamiento en CSV y SQLite
- Gráficos en tiempo real
- Alertas por correo/Telegram
- Predicción del clima simple
"""

import random
import time
from datetime import datetime
from dataclasses import dataclass
from typing import List, Optional
import json


@dataclass
class LecturaMeteorologica:
    """Representa una lectura de la estación meteorológica."""
    timestamp: datetime
    temperatura: float
    humedad: float
    presion: float

    def to_dict(self):
        return {
            'timestamp': self.timestamp.isoformat(),
            'temperatura': self.temperatura,
            'humedad': self.humedad,
            'presion': self.presion
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            timestamp=datetime.fromisoformat(data['timestamp']),
            temperatura=data['temperatura'],
            humedad=data['humedad'],
            presion=data['presion']
        )


class SensorSimulado:
    """Simula sensores meteorológicos."""

    def __init__(self):
        self.temp_base = 22.0
        self.hum_base = 60.0
        self.pres_base = 1013.25

    def leer_temperatura(self) -> float:
        # Simular variación diaria
        hora = datetime.now().hour
        variacion_diaria = 5 * (1 - abs(hora - 14) / 14)  # Más calor al mediodía
        return round(self.temp_base + variacion_diaria + random.uniform(-2, 2), 1)

    def leer_humedad(self) -> float:
        return round(self.hum_base + random.uniform(-10, 10), 1)

    def leer_presion(self) -> float:
        return round(self.pres_base + random.uniform(-5, 5), 2)


class EstacionMeteorologica:
    """Sistema completo de estación meteorológica."""

    def __init__(self, intervalo_lectura: int = 60):
        self.sensor = SensorSimulado()
        self.lecturas: List[LecturaMeteorologica] = []
        self.intervalo = intervalo_lectura
        self.alertas_config = {
            'temp_max': 35.0,
            'temp_min': 5.0,
            'hum_max': 90.0,
            'hum_min': 20.0
        }

    def realizar_lectura(self) -> LecturaMeteorologica:
        """Realiza una lectura completa de todos los sensores."""
        lectura = LecturaMeteorologica(
            timestamp=datetime.now(),
            temperatura=self.sensor.leer_temperatura(),
            humedad=self.sensor.leer_humedad(),
            presion=self.sensor.leer_presion()
        )
        self.lecturas.append(lectura)
        self._verificar_alertas(lectura)
        return lectura

    def _verificar_alertas(self, lectura: LecturaMeteorologica):
        """Verifica si hay condiciones de alerta."""
        alertas = []

        if lectura.temperatura > self.alertas_config['temp_max']:
            alertas.append(f"⚠️ Temperatura alta: {lectura.temperatura}°C")
        if lectura.temperatura < self.alertas_config['temp_min']:
            alertas.append(f"⚠️ Temperatura baja: {lectura.temperatura}°C")
        if lectura.humedad > self.alertas_config['hum_max']:
            alertas.append(f"⚠️ Humedad alta: {lectura.humedad}%")
        if lectura.humedad < self.alertas_config['hum_min']:
            alertas.append(f"⚠️ Humedad baja: {lectura.humedad}%")

        for alerta in alertas:
            print(alerta)

    def estadisticas(self, ultimas_n: int = 24) -> dict:
        """Calcula estadísticas de las últimas N lecturas."""
        lecturas = self.lecturas[-ultimas_n:] if len(self.lecturas) > ultimas_n else self.lecturas

        if not lecturas:
            return {}

        temps = [l.temperatura for l in lecturas]
        hums = [l.humedad for l in lecturas]
        press = [l.presion for l in lecturas]

        return {
            'temperatura': {
                'min': min(temps),
                'max': max(temps),
                'promedio': sum(temps) / len(temps)
            },
            'humedad': {
                'min': min(hums),
                'max': max(hums),
                'promedio': sum(hums) / len(hums)
            },
            'presion': {
                'min': min(press),
                'max': max(press),
                'promedio': sum(press) / len(press)
            },
            'lecturas_totales': len(lecturas)
        }

    def tendencia_presion(self) -> str:
        """Predice el clima basado en la tendencia de presión."""
        if len(self.lecturas) < 3:
            return "Datos insuficientes"

        ultimas = [l.presion for l in self.lecturas[-6:]]
        diferencia = ultimas[-1] - ultimas[0]

        if diferencia > 2:
            return "🌤️ Mejorando - Probable buen tiempo"
        elif diferencia < -2:
            return "🌧️ Empeorando - Posible lluvia"
        else:
            return "🌥️ Estable - Sin cambios significativos"

    def guardar_csv(self, archivo: str = "estacion_meteo.csv"):
        """Guarda todas las lecturas en CSV."""
        with open(archivo, 'w') as f:
            f.write("timestamp,temperatura,humedad,presion\n")
            for l in self.lecturas:
                f.write(f"{l.timestamp.isoformat()},{l.temperatura},{l.humedad},{l.presion}\n")

    def mostrar_dashboard(self):
        """Muestra un dashboard en consola."""
        if not self.lecturas:
            print("Sin datos disponibles")
            return

        ultima = self.lecturas[-1]
        stats = self.estadisticas()

        print("\n" + "="*60)
        print("           🌡️ ESTACIÓN METEOROLÓGICA 🌡️")
        print("="*60)
        print(f"\n📅 Última lectura: {ultima.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n{'─'*60}")
        print(f"  🌡️  Temperatura:  {ultima.temperatura:>6.1f} °C  (Min: {stats['temperatura']['min']:.1f}, Max: {stats['temperatura']['max']:.1f})")
        print(f"  💧 Humedad:      {ultima.humedad:>6.1f} %   (Min: {stats['humedad']['min']:.1f}, Max: {stats['humedad']['max']:.1f})")
        print(f"  📊 Presión:      {ultima.presion:>6.1f} hPa (Min: {stats['presion']['min']:.1f}, Max: {stats['presion']['max']:.1f})")
        print(f"{'─'*60}")
        print(f"\n📈 Tendencia: {self.tendencia_presion()}")
        print("="*60)


# Demo de la Estación Meteorológica
print("="*60)
print("PROYECTO 1: ESTACIÓN METEOROLÓGICA")
print("="*60)

estacion = EstacionMeteorologica()

# Simular varias lecturas
for _ in range(10):
    estacion.realizar_lectura()
    time.sleep(0.1)  # Reducido para demo

estacion.mostrar_dashboard()


# ============================================================================
# PROYECTO 2: SISTEMA DE CONTROL DE ACCESO
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de control de acceso con RFID, teclado, y registro de eventos.

COMPONENTES ARDUINO:
- Lector RFID RC522
- Teclado 4x4
- Servo para cerradura
- LCD 16x2
- Buzzer

FUNCIONALIDADES:
- Registro de tarjetas RFID
- Verificación por PIN
- Registro de accesos
- Horarios permitidos
- Alertas de intentos fallidos
"""

from enum import Enum


class NivelAcceso(Enum):
    VISITANTE = 1
    EMPLEADO = 2
    SUPERVISOR = 3
    ADMINISTRADOR = 4


@dataclass
class Usuario:
    id: str
    nombre: str
    tarjeta_rfid: str
    pin: str
    nivel_acceso: NivelAcceso
    activo: bool = True
    horario_inicio: int = 0  # Hora de inicio permitida
    horario_fin: int = 24    # Hora de fin permitida


@dataclass
class RegistroAcceso:
    timestamp: datetime
    usuario_id: str
    tipo: str  # ENTRADA, SALIDA, DENEGADO
    metodo: str  # RFID, PIN, AMBOS
    ubicacion: str


class SistemaControlAcceso:
    """Sistema completo de control de acceso."""

    def __init__(self):
        self.usuarios: dict[str, Usuario] = {}
        self.registros: List[RegistroAcceso] = []
        self.intentos_fallidos: dict[str, int] = {}
        self.max_intentos = 3
        self.puerta_abierta = False

    def registrar_usuario(self, usuario: Usuario):
        """Registra un nuevo usuario."""
        self.usuarios[usuario.id] = usuario
        print(f"✅ Usuario {usuario.nombre} registrado")

    def verificar_rfid(self, tarjeta: str) -> Optional[Usuario]:
        """Verifica una tarjeta RFID."""
        for usuario in self.usuarios.values():
            if usuario.tarjeta_rfid == tarjeta and usuario.activo:
                return usuario
        return None

    def verificar_pin(self, usuario_id: str, pin: str) -> bool:
        """Verifica el PIN de un usuario."""
        if usuario_id in self.usuarios:
            return self.usuarios[usuario_id].pin == pin
        return False

    def verificar_horario(self, usuario: Usuario) -> bool:
        """Verifica si el usuario puede acceder en el horario actual."""
        hora_actual = datetime.now().hour
        return usuario.horario_inicio <= hora_actual < usuario.horario_fin

    def intentar_acceso(self, tarjeta: str = None, pin: str = None, ubicacion: str = "Principal") -> bool:
        """Intenta realizar un acceso."""
        metodo = []
        usuario = None

        # Verificar RFID
        if tarjeta:
            usuario = self.verificar_rfid(tarjeta)
            if usuario:
                metodo.append("RFID")

        # Verificar PIN
        if pin and usuario:
            if self.verificar_pin(usuario.id, pin):
                metodo.append("PIN")
            else:
                self._registrar_intento_fallido(usuario.id)
                self._registrar_acceso(usuario.id, "DENEGADO", "PIN_INCORRECTO", ubicacion)
                print("❌ PIN incorrecto")
                return False

        if not usuario:
            print("❌ Tarjeta no reconocida")
            return False

        # Verificar horario
        if not self.verificar_horario(usuario):
            self._registrar_acceso(usuario.id, "DENEGADO", "FUERA_DE_HORARIO", ubicacion)
            print(f"❌ Acceso fuera de horario para {usuario.nombre}")
            return False

        # Acceso concedido
        self._registrar_acceso(usuario.id, "ENTRADA", "/".join(metodo), ubicacion)
        self.puerta_abierta = True
        print(f"✅ Acceso concedido a {usuario.nombre}")
        return True

    def _registrar_intento_fallido(self, usuario_id: str):
        """Registra un intento fallido."""
        self.intentos_fallidos[usuario_id] = self.intentos_fallidos.get(usuario_id, 0) + 1
        if self.intentos_fallidos[usuario_id] >= self.max_intentos:
            self.usuarios[usuario_id].activo = False
            print(f"🚨 ALERTA: Usuario {usuario_id} bloqueado por intentos fallidos")

    def _registrar_acceso(self, usuario_id: str, tipo: str, metodo: str, ubicacion: str):
        """Registra un evento de acceso."""
        registro = RegistroAcceso(
            timestamp=datetime.now(),
            usuario_id=usuario_id,
            tipo=tipo,
            metodo=metodo,
            ubicacion=ubicacion
        )
        self.registros.append(registro)

    def reporte_accesos(self, fecha: datetime = None):
        """Genera un reporte de accesos."""
        if fecha is None:
            fecha = datetime.now().date()

        registros_dia = [r for r in self.registros
                        if r.timestamp.date() == fecha]

        print(f"\n📊 REPORTE DE ACCESOS - {fecha}")
        print("="*60)

        for r in registros_dia:
            usuario = self.usuarios.get(r.usuario_id)
            nombre = usuario.nombre if usuario else "Desconocido"
            emoji = "✅" if r.tipo == "ENTRADA" else "❌"
            print(f"{emoji} {r.timestamp.strftime('%H:%M:%S')} | {nombre} | {r.tipo} | {r.metodo}")

        print(f"\nTotal: {len(registros_dia)} registros")


# Demo del Sistema de Control de Acceso
print("\n" + "="*60)
print("PROYECTO 2: SISTEMA DE CONTROL DE ACCESO")
print("="*60)

sistema_acceso = SistemaControlAcceso()

# Registrar usuarios
sistema_acceso.registrar_usuario(Usuario(
    id="001", nombre="Juan García", tarjeta_rfid="A1B2C3D4",
    pin="1234", nivel_acceso=NivelAcceso.EMPLEADO
))
sistema_acceso.registrar_usuario(Usuario(
    id="002", nombre="María López", tarjeta_rfid="E5F6G7H8",
    pin="5678", nivel_acceso=NivelAcceso.ADMINISTRADOR
))

# Simular accesos
print("\n--- Simulación de accesos ---")
sistema_acceso.intentar_acceso(tarjeta="A1B2C3D4", pin="1234")
sistema_acceso.intentar_acceso(tarjeta="E5F6G7H8", pin="5678")
sistema_acceso.intentar_acceso(tarjeta="INVALIDA")
sistema_acceso.intentar_acceso(tarjeta="A1B2C3D4", pin="0000")

sistema_acceso.reporte_accesos()


# ============================================================================
# PROYECTO 3: MONITOR DE ENERGÍA
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de monitoreo de consumo eléctrico en tiempo real.

COMPONENTES ARDUINO:
- Sensor de corriente ACS712
- Sensor de voltaje ZMPT101B
- Display OLED
- Módulo SD Card

FUNCIONALIDADES:
- Medición de voltaje, corriente y potencia
- Cálculo de consumo (kWh)
- Estimación de costo
- Gráficos de consumo por hora/día
- Alertas de consumo excesivo
"""

class MonitorEnergia:
    """Sistema de monitoreo de energía eléctrica."""

    def __init__(self, precio_kwh: float = 0.95):
        self.precio_kwh = precio_kwh
        self.lecturas: List[dict] = []
        self.consumo_acumulado = 0.0  # kWh
        self.alerta_potencia = 3000  # Watts

    def leer_sensores(self) -> dict:
        """Lee los sensores de energía (simulado)."""
        # Simular valores típicos domésticos
        hora = datetime.now().hour

        # Patrón de consumo: más en mañana y noche
        if 6 <= hora < 9 or 18 <= hora < 22:
            potencia_base = random.uniform(500, 2000)
        elif 9 <= hora < 18:
            potencia_base = random.uniform(200, 800)
        else:
            potencia_base = random.uniform(50, 200)

        voltaje = random.uniform(118, 122)
        corriente = potencia_base / voltaje
        potencia = voltaje * corriente
        factor_potencia = random.uniform(0.85, 0.98)

        return {
            'timestamp': datetime.now(),
            'voltaje': round(voltaje, 1),
            'corriente': round(corriente, 2),
            'potencia': round(potencia, 1),
            'factor_potencia': round(factor_potencia, 2)
        }

    def registrar_lectura(self):
        """Registra una nueva lectura."""
        lectura = self.leer_sensores()
        self.lecturas.append(lectura)

        # Calcular consumo (asumiendo 1 segundo entre lecturas)
        kwh = (lectura['potencia'] / 1000) / 3600
        self.consumo_acumulado += kwh

        # Verificar alertas
        if lectura['potencia'] > self.alerta_potencia:
            print(f"⚠️ ALERTA: Consumo alto detectado: {lectura['potencia']:.0f}W")

        return lectura

    def consumo_periodo(self, inicio: datetime, fin: datetime) -> float:
        """Calcula el consumo en un período."""
        lecturas_periodo = [l for l in self.lecturas
                          if inicio <= l['timestamp'] <= fin]

        if not lecturas_periodo:
            return 0.0

        # Aproximar consumo
        potencia_promedio = sum(l['potencia'] for l in lecturas_periodo) / len(lecturas_periodo)
        horas = (fin - inicio).total_seconds() / 3600
        return (potencia_promedio * horas) / 1000  # kWh

    def costo_estimado(self) -> float:
        """Calcula el costo estimado."""
        return self.consumo_acumulado * self.precio_kwh

    def mostrar_dashboard(self):
        """Muestra dashboard de energía."""
        if not self.lecturas:
            print("Sin datos")
            return

        ultima = self.lecturas[-1]

        print("\n" + "="*60)
        print("           ⚡ MONITOR DE ENERGÍA ⚡")
        print("="*60)
        print(f"\n📅 {ultima['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n{'─'*60}")
        print(f"  🔌 Voltaje:        {ultima['voltaje']:>8.1f} V")
        print(f"  ⚡ Corriente:      {ultima['corriente']:>8.2f} A")
        print(f"  💡 Potencia:       {ultima['potencia']:>8.1f} W")
        print(f"  📊 Factor Pot.:    {ultima['factor_potencia']:>8.2f}")
        print(f"{'─'*60}")
        print(f"  📈 Consumo Total:  {self.consumo_acumulado:>8.4f} kWh")
        print(f"  💰 Costo Est.:     ${self.costo_estimado():>7.2f}")
        print("="*60)


# Demo del Monitor de Energía
print("\n" + "="*60)
print("PROYECTO 3: MONITOR DE ENERGÍA")
print("="*60)

monitor = MonitorEnergia(precio_kwh=0.95)

# Simular lecturas
for _ in range(20):
    monitor.registrar_lectura()
    time.sleep(0.05)

monitor.mostrar_dashboard()


# ============================================================================
# PROYECTO 4: SISTEMA DE RIEGO AUTOMATIZADO
# ============================================================================
"""
DESCRIPCIÓN:
Sistema inteligente de riego para jardines/huertos.

COMPONENTES ARDUINO:
- Sensores de humedad de suelo
- Sensor de lluvia
- DHT22 (temperatura/humedad ambiente)
- Relés para válvulas
- RTC para programación

FUNCIONALIDADES:
- Monitoreo de humedad del suelo
- Riego automático por zonas
- Programación horaria
- Ajuste según clima
- Registro de riegos
"""

class ZonaRiego:
    """Representa una zona de riego."""

    def __init__(self, id: int, nombre: str, umbral_humedad: int = 40):
        self.id = id
        self.nombre = nombre
        self.umbral_humedad = umbral_humedad
        self.valvula_abierta = False
        self.humedad_actual = 50
        self.ultimo_riego: Optional[datetime] = None

    def leer_humedad(self) -> int:
        """Lee la humedad del suelo (simulado)."""
        # Simular evaporación gradual
        if self.valvula_abierta:
            self.humedad_actual = min(100, self.humedad_actual + 5)
        else:
            self.humedad_actual = max(0, self.humedad_actual - random.randint(0, 2))
        return self.humedad_actual

    def necesita_riego(self) -> bool:
        """Verifica si la zona necesita riego."""
        return self.humedad_actual < self.umbral_humedad

    def abrir_valvula(self):
        """Abre la válvula de riego."""
        self.valvula_abierta = True
        print(f"🚿 {self.nombre}: Válvula ABIERTA")

    def cerrar_valvula(self):
        """Cierra la válvula de riego."""
        self.valvula_abierta = False
        self.ultimo_riego = datetime.now()
        print(f"🚫 {self.nombre}: Válvula CERRADA")


class SistemaRiego:
    """Sistema completo de riego automatizado."""

    def __init__(self):
        self.zonas: List[ZonaRiego] = []
        self.modo_automatico = True
        self.sensor_lluvia = False
        self.temperatura_ambiente = 25
        self.humedad_ambiente = 60
        self.historial_riegos: List[dict] = []

    def agregar_zona(self, zona: ZonaRiego):
        """Agrega una zona de riego."""
        self.zonas.append(zona)

    def leer_sensores_ambiente(self):
        """Lee sensores ambientales (simulado)."""
        self.temperatura_ambiente = round(random.uniform(20, 35), 1)
        self.humedad_ambiente = round(random.uniform(40, 80), 1)
        self.sensor_lluvia = random.random() < 0.1  # 10% de probabilidad de lluvia

    def ciclo_riego(self):
        """Ejecuta un ciclo de verificación de riego."""
        self.leer_sensores_ambiente()

        if self.sensor_lluvia:
            print("🌧️ Lluvia detectada - Riego suspendido")
            for zona in self.zonas:
                if zona.valvula_abierta:
                    zona.cerrar_valvula()
            return

        for zona in self.zonas:
            humedad = zona.leer_humedad()

            if self.modo_automatico:
                if zona.necesita_riego() and not zona.valvula_abierta:
                    zona.abrir_valvula()
                    self._registrar_riego(zona, "INICIO")
                elif humedad >= 70 and zona.valvula_abierta:
                    zona.cerrar_valvula()
                    self._registrar_riego(zona, "FIN")

    def _registrar_riego(self, zona: ZonaRiego, tipo: str):
        """Registra un evento de riego."""
        self.historial_riegos.append({
            'timestamp': datetime.now(),
            'zona': zona.nombre,
            'tipo': tipo,
            'humedad': zona.humedad_actual
        })

    def mostrar_estado(self):
        """Muestra el estado del sistema."""
        print("\n" + "="*60)
        print("           🌱 SISTEMA DE RIEGO 🌱")
        print("="*60)
        print(f"\n🌡️ Temperatura: {self.temperatura_ambiente}°C")
        print(f"💧 Humedad Amb: {self.humedad_ambiente}%")
        print(f"🌧️ Lluvia: {'Sí' if self.sensor_lluvia else 'No'}")
        print(f"⚙️ Modo: {'Automático' if self.modo_automatico else 'Manual'}")
        print(f"\n{'─'*60}")
        print(f"{'Zona':<15} {'Humedad':<12} {'Estado':<12} {'Último Riego'}")
        print(f"{'─'*60}")

        for zona in self.zonas:
            estado = "🚿 REGANDO" if zona.valvula_abierta else "⏸️ ESPERA"
            ultimo = zona.ultimo_riego.strftime('%H:%M') if zona.ultimo_riego else "Nunca"
            print(f"{zona.nombre:<15} {zona.humedad_actual:>3}% {'█' * (zona.humedad_actual // 10):<10} {estado:<12} {ultimo}")

        print("="*60)


# Demo del Sistema de Riego
print("\n" + "="*60)
print("PROYECTO 4: SISTEMA DE RIEGO AUTOMATIZADO")
print("="*60)

riego = SistemaRiego()
riego.agregar_zona(ZonaRiego(1, "Jardín Frontal", umbral_humedad=35))
riego.agregar_zona(ZonaRiego(2, "Huerto", umbral_humedad=45))
riego.agregar_zona(ZonaRiego(3, "Macetas", umbral_humedad=40))

# Simular ciclos de riego
for _ in range(5):
    riego.ciclo_riego()
    time.sleep(0.1)

riego.mostrar_estado()


# ============================================================================
# RESUMEN DEL MÓDULO
# ============================================================================
"""
PROYECTOS DESARROLLADOS:

1. ESTACIÓN METEOROLÓGICA
   - Clases: LecturaMeteorologica, SensorSimulado, EstacionMeteorologica
   - Conceptos: Dataclasses, estadísticas, almacenamiento CSV

2. SISTEMA DE CONTROL DE ACCESO
   - Clases: Usuario, RegistroAcceso, SistemaControlAcceso
   - Conceptos: Enums, autenticación, seguridad

3. MONITOR DE ENERGÍA
   - Clase: MonitorEnergia
   - Conceptos: Mediciones eléctricas, cálculo de costos

4. SISTEMA DE RIEGO
   - Clases: ZonaRiego, SistemaRiego
   - Conceptos: Control automático, sensores múltiples

PATRONES UTILIZADOS:
- Programación Orientada a Objetos
- Composición de clases
- Simulación de hardware
- Almacenamiento de datos
- Interfaces de usuario en consola

EXTENSIONES POSIBLES:
- Interfaces gráficas con Tkinter
- Bases de datos SQLite
- APIs REST con Flask
- Notificaciones por email/Telegram
- Integración con servicios cloud
"""
