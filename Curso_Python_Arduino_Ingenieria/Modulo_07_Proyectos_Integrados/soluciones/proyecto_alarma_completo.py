"""
================================================================================
MÓDULO 7: PROYECTOS INTEGRADOS
SOLUCIÓN COMPLETA: SISTEMA DE ALARMA INTELIGENTE
================================================================================
Universidad - Ingeniería 1er Año
================================================================================

Este es un ejemplo completo de cómo desarrollar el Proyecto A:
Sistema de Alarma Inteligente.
================================================================================
"""

import random
import time
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from enum import Enum
from dataclasses import dataclass, field
from abc import ABC, abstractmethod
import threading

# ============================================================================
# ENUMERACIONES Y CONFIGURACIÓN
# ============================================================================

class EstadoAlarma(Enum):
    """Estados posibles del sistema de alarma."""
    DESARMADO = "DESARMADO"
    ARMADO_TOTAL = "ARMADO_TOTAL"
    ARMADO_PERIMETRAL = "ARMADO_PERIMETRAL"
    ALARMA_ACTIVA = "ALARMA_ACTIVA"
    EMERGENCIA = "EMERGENCIA"


class TipoSensor(Enum):
    """Tipos de sensores soportados."""
    PIR = "Movimiento PIR"
    MAGNETICO = "Magnético Puerta/Ventana"
    HUMO = "Detector de Humo"
    GAS = "Detector de Gas"
    VIBRACION = "Vibración/Rotura"
    INUNDACION = "Inundación"


class NivelAcceso(Enum):
    """Niveles de acceso de usuarios."""
    USUARIO = 1
    ADMINISTRADOR = 2
    MASTER = 3


# ============================================================================
# CLASES DE DATOS
# ============================================================================

@dataclass
class Usuario:
    """Representa un usuario del sistema."""
    id: str
    nombre: str
    pin: str
    nivel: NivelAcceso
    activo: bool = True
    intentos_fallidos: int = 0
    ultimo_acceso: Optional[datetime] = None


@dataclass
class Zona:
    """Representa una zona de la propiedad."""
    id: int
    nombre: str
    tipo: str  # "interior", "perimetral", "24h"
    activa: bool = True
    sensores: List[str] = field(default_factory=list)


@dataclass
class Evento:
    """Representa un evento del sistema."""
    timestamp: datetime
    tipo: str
    descripcion: str
    zona: Optional[str] = None
    usuario: Optional[str] = None
    sensor: Optional[str] = None


# ============================================================================
# CLASES DE SENSORES
# ============================================================================

class Sensor(ABC):
    """Clase base abstracta para sensores."""

    _id_counter = 0

    def __init__(self, nombre: str, zona_id: int, tipo: TipoSensor):
        Sensor._id_counter += 1
        self.id = f"SENS_{Sensor._id_counter:03d}"
        self.nombre = nombre
        self.zona_id = zona_id
        self.tipo = tipo
        self.activo = True
        self.disparado = False
        self.ultimo_estado = False
        self.bateria = 100  # Porcentaje

    @abstractmethod
    def leer(self) -> bool:
        """Lee el estado del sensor."""
        pass

    def verificar_bateria(self) -> bool:
        """Verifica el nivel de batería."""
        # Simular descarga lenta
        self.bateria = max(0, self.bateria - random.uniform(0, 0.1))
        return self.bateria > 10


class SensorPIR(Sensor):
    """Sensor de movimiento PIR."""

    def __init__(self, nombre: str, zona_id: int, sensibilidad: int = 5):
        super().__init__(nombre, zona_id, TipoSensor.PIR)
        self.sensibilidad = sensibilidad  # 1-10

    def leer(self) -> bool:
        """Simula detección de movimiento."""
        if not self.activo:
            return False

        # Probabilidad de detección basada en sensibilidad
        prob = self.sensibilidad / 100
        self.disparado = random.random() < prob
        return self.disparado


class SensorMagnetico(Sensor):
    """Sensor magnético para puertas/ventanas."""

    def __init__(self, nombre: str, zona_id: int):
        super().__init__(nombre, zona_id, TipoSensor.MAGNETICO)
        self.abierto = False

    def leer(self) -> bool:
        """Simula estado de puerta/ventana."""
        if not self.activo:
            return False

        # Simular apertura ocasional
        if random.random() < 0.05:
            self.abierto = not self.abierto

        self.disparado = self.abierto
        return self.disparado


class SensorHumo(Sensor):
    """Detector de humo."""

    def __init__(self, nombre: str, zona_id: int):
        super().__init__(nombre, zona_id, TipoSensor.HUMO)
        self.nivel_humo = 0

    def leer(self) -> bool:
        """Simula detección de humo."""
        if not self.activo:
            return False

        # Simular nivel de humo
        self.nivel_humo = max(0, self.nivel_humo + random.uniform(-5, 2))
        self.disparado = self.nivel_humo > 50
        return self.disparado


# ============================================================================
# CLASE PRINCIPAL: SISTEMA DE ALARMA
# ============================================================================

class SistemaAlarma:
    """Sistema de alarma inteligente completo."""

    def __init__(self, nombre: str = "Sistema de Alarma"):
        self.nombre = nombre
        self.estado = EstadoAlarma.DESARMADO
        self.usuarios: Dict[str, Usuario] = {}
        self.zonas: Dict[int, Zona] = {}
        self.sensores: Dict[str, Sensor] = {}
        self.eventos: List[Evento] = []

        # Configuración
        self.tiempo_entrada = 30  # segundos
        self.tiempo_salida = 60  # segundos
        self.max_intentos_pin = 3
        self.codigo_panico = "9999"
        self.codigo_coaccion = "1379"  # Código bajo coacción

        # Estado interno
        self.sirena_activa = False
        self.temporizador_activo = False
        self.cuenta_regresiva = 0

        # Inicializar sistema
        self._inicializar_sistema()

    def _inicializar_sistema(self):
        """Inicializa zonas y sensores de demostración."""
        # Crear zonas
        self.zonas[1] = Zona(1, "Entrada Principal", "perimetral")
        self.zonas[2] = Zona(2, "Sala de Estar", "interior")
        self.zonas[3] = Zona(3, "Cocina", "interior")
        self.zonas[4] = Zona(4, "Dormitorios", "interior")
        self.zonas[5] = Zona(5, "Garaje", "perimetral")

        # Crear sensores
        self._agregar_sensor(SensorMagnetico("Puerta Principal", 1))
        self._agregar_sensor(SensorPIR("PIR Entrada", 1))
        self._agregar_sensor(SensorPIR("PIR Sala", 2))
        self._agregar_sensor(SensorHumo("Humo Cocina", 3))
        self._agregar_sensor(SensorPIR("PIR Dormitorio", 4))
        self._agregar_sensor(SensorMagnetico("Puerta Garaje", 5))

        # Crear usuario administrador por defecto
        self.agregar_usuario("admin", "Administrador", "1234", NivelAcceso.MASTER)

        self._registrar_evento("SISTEMA", "Sistema inicializado correctamente")

    def _agregar_sensor(self, sensor: Sensor):
        """Agrega un sensor al sistema."""
        self.sensores[sensor.id] = sensor
        if sensor.zona_id in self.zonas:
            self.zonas[sensor.zona_id].sensores.append(sensor.id)

    def _registrar_evento(self, tipo: str, descripcion: str,
                          zona: str = None, usuario: str = None, sensor: str = None):
        """Registra un evento en el historial."""
        evento = Evento(
            timestamp=datetime.now(),
            tipo=tipo,
            descripcion=descripcion,
            zona=zona,
            usuario=usuario,
            sensor=sensor
        )
        self.eventos.append(evento)

        # Mantener solo los últimos 1000 eventos
        if len(self.eventos) > 1000:
            self.eventos = self.eventos[-1000:]

    # ========================================================================
    # GESTIÓN DE USUARIOS
    # ========================================================================

    def agregar_usuario(self, id: str, nombre: str, pin: str, nivel: NivelAcceso) -> bool:
        """Agrega un nuevo usuario al sistema."""
        if id in self.usuarios:
            return False

        self.usuarios[id] = Usuario(
            id=id,
            nombre=nombre,
            pin=pin,
            nivel=nivel
        )
        self._registrar_evento("USUARIO", f"Usuario '{nombre}' creado", usuario=id)
        return True

    def verificar_pin(self, pin: str) -> Optional[Usuario]:
        """Verifica un PIN y retorna el usuario correspondiente."""
        for usuario in self.usuarios.values():
            if usuario.pin == pin and usuario.activo:
                usuario.intentos_fallidos = 0
                usuario.ultimo_acceso = datetime.now()
                return usuario

        # Registrar intento fallido
        self._registrar_evento("SEGURIDAD", "Intento de acceso con PIN incorrecto")
        return None

    # ========================================================================
    # CONTROL DEL SISTEMA
    # ========================================================================

    def armar(self, pin: str, modo: str = "total") -> bool:
        """
        Arma el sistema de alarma.

        Args:
            pin: Código PIN del usuario
            modo: "total" o "perimetral"
        """
        # Verificar PIN
        usuario = self.verificar_pin(pin)
        if not usuario:
            return False

        # Verificar código de pánico
        if pin == self.codigo_panico:
            self._activar_panico(usuario)
            return True

        # Verificar estado actual
        if self.estado != EstadoAlarma.DESARMADO:
            print("  ⚠️ El sistema ya está armado")
            return False

        # Verificar sensores antes de armar
        sensores_abiertos = self._verificar_sensores_abiertos(modo)
        if sensores_abiertos:
            print(f"  ⚠️ No se puede armar. Sensores abiertos: {sensores_abiertos}")
            return False

        # Iniciar cuenta regresiva de salida
        print(f"\n  🔒 Armando sistema en modo {modo.upper()}...")
        print(f"  ⏱️ Tiempo de salida: {self.tiempo_salida} segundos")

        # En un sistema real, aquí habría una cuenta regresiva
        time.sleep(1)  # Simulación reducida

        if modo == "total":
            self.estado = EstadoAlarma.ARMADO_TOTAL
        else:
            self.estado = EstadoAlarma.ARMADO_PERIMETRAL

        self._registrar_evento("ARMADO", f"Sistema armado en modo {modo}",
                               usuario=usuario.id)

        print(f"  ✅ Sistema ARMADO ({modo})")
        return True

    def desarmar(self, pin: str) -> bool:
        """Desarma el sistema de alarma."""
        # Verificar PIN
        usuario = self.verificar_pin(pin)
        if not usuario:
            self._registrar_evento("SEGURIDAD", "Intento de desarme con PIN incorrecto")
            return False

        # Verificar código de coacción
        if pin == self.codigo_coaccion:
            self._activar_coaccion(usuario)
            # Desarmar normalmente pero enviar alerta silenciosa
            self.estado = EstadoAlarma.DESARMADO
            return True

        # Desarmar
        self.estado = EstadoAlarma.DESARMADO
        self.sirena_activa = False

        self._registrar_evento("DESARMADO", "Sistema desarmado", usuario=usuario.id)
        print("  🔓 Sistema DESARMADO")
        return True

    def _verificar_sensores_abiertos(self, modo: str) -> List[str]:
        """Verifica si hay sensores abiertos antes de armar."""
        abiertos = []

        for sensor in self.sensores.values():
            zona = self.zonas.get(sensor.zona_id)
            if not zona:
                continue

            # En modo perimetral, solo verificar zonas perimetrales
            if modo == "perimetral" and zona.tipo != "perimetral":
                continue

            if isinstance(sensor, SensorMagnetico) and sensor.abierto:
                abiertos.append(f"{sensor.nombre} ({zona.nombre})")

        return abiertos

    def _activar_panico(self, usuario: Usuario):
        """Activa el modo pánico."""
        self.estado = EstadoAlarma.EMERGENCIA
        self.sirena_activa = True
        self._registrar_evento("EMERGENCIA", "¡BOTÓN DE PÁNICO ACTIVADO!",
                               usuario=usuario.id)
        print("  🚨 ¡¡¡PÁNICO ACTIVADO!!!")

    def _activar_coaccion(self, usuario: Usuario):
        """Activa el código de coacción (alerta silenciosa)."""
        self._registrar_evento("COACCION",
                               "¡ALERTA! Código de coacción utilizado. Posible amenaza.",
                               usuario=usuario.id)
        # En un sistema real, enviaría alerta a central de monitoreo

    # ========================================================================
    # MONITOREO DE SENSORES
    # ========================================================================

    def ciclo_monitoreo(self) -> List[Dict]:
        """Ejecuta un ciclo de monitoreo de todos los sensores."""
        alertas = []

        if self.estado == EstadoAlarma.DESARMADO:
            return alertas

        for sensor_id, sensor in self.sensores.items():
            if not sensor.activo:
                continue

            zona = self.zonas.get(sensor.zona_id)
            if not zona or not zona.activa:
                continue

            # En modo perimetral, ignorar zonas interiores
            if (self.estado == EstadoAlarma.ARMADO_PERIMETRAL and
                zona.tipo == "interior"):
                continue

            # Leer sensor
            if sensor.leer():
                alerta = {
                    'sensor_id': sensor_id,
                    'sensor_nombre': sensor.nombre,
                    'tipo': sensor.tipo.value,
                    'zona': zona.nombre,
                    'timestamp': datetime.now()
                }
                alertas.append(alerta)

                # Registrar y activar alarma
                self._registrar_evento("INTRUSION",
                                       f"¡Detección en {sensor.nombre}!",
                                       zona=zona.nombre,
                                       sensor=sensor_id)

                if self.estado != EstadoAlarma.ALARMA_ACTIVA:
                    self._activar_alarma(sensor, zona)

            # Verificar batería
            if not sensor.verificar_bateria():
                self._registrar_evento("MANTENIMIENTO",
                                       f"Batería baja en {sensor.nombre}",
                                       sensor=sensor_id)

        return alertas

    def _activar_alarma(self, sensor: Sensor, zona: Zona):
        """Activa la alarma por detección de intruso."""
        # Si es zona de entrada, dar tiempo de entrada
        if zona.tipo == "perimetral" and isinstance(sensor, SensorMagnetico):
            print(f"\n  ⚠️ Entrada detectada en {zona.nombre}")
            print(f"  ⏱️ Tiempo para desarmar: {self.tiempo_entrada} segundos")
            # En sistema real, iniciar temporizador
            time.sleep(0.5)  # Simulación

        self.estado = EstadoAlarma.ALARMA_ACTIVA
        self.sirena_activa = True
        print(f"\n  🚨 ¡¡¡ALARMA!!! - {sensor.nombre} en {zona.nombre}")

    # ========================================================================
    # INTERFAZ DE USUARIO
    # ========================================================================

    def mostrar_estado(self):
        """Muestra el estado actual del sistema."""
        estados_visual = {
            EstadoAlarma.DESARMADO: ("🔓", "DESARMADO", "Sistema desactivado"),
            EstadoAlarma.ARMADO_TOTAL: ("🔒", "ARMADO TOTAL", "Todos los sensores activos"),
            EstadoAlarma.ARMADO_PERIMETRAL: ("🔐", "ARMADO PERIMETRAL", "Solo perímetro activo"),
            EstadoAlarma.ALARMA_ACTIVA: ("🚨", "¡ALARMA!", "Intrusión detectada"),
            EstadoAlarma.EMERGENCIA: ("🆘", "EMERGENCIA", "Pánico activado")
        }

        emoji, titulo, desc = estados_visual[self.estado]

        print("\n  " + "═" * 60)
        print(f"           {emoji} SISTEMA DE ALARMA - {titulo}")
        print("  " + "═" * 60)
        print(f"  Estado: {desc}")
        print(f"  Sirena: {'🔊 ACTIVA' if self.sirena_activa else '🔇 Inactiva'}")
        print(f"  Sensores: {len(self.sensores)} | Zonas: {len(self.zonas)}")
        print("  " + "─" * 60)

        # Mostrar zonas
        print("  ZONAS:")
        for zona in self.zonas.values():
            estado_zona = "✓" if zona.activa else "✗"
            sensores_zona = len(zona.sensores)
            print(f"    {estado_zona} {zona.nombre} ({zona.tipo}) - {sensores_zona} sensores")

        print("  " + "═" * 60)

    def mostrar_sensores(self):
        """Muestra el estado de todos los sensores."""
        print("\n  " + "═" * 60)
        print("           📡 ESTADO DE SENSORES")
        print("  " + "═" * 60)
        print(f"  {'ID':<12} {'Nombre':<20} {'Tipo':<15} {'Estado':<10} {'Batería'}")
        print("  " + "─" * 60)

        for sensor in self.sensores.values():
            zona = self.zonas.get(sensor.zona_id)
            estado = "🔴 ACTIVO" if sensor.disparado else "🟢 Normal"
            bateria = f"{sensor.bateria:.0f}%" if sensor.bateria > 20 else f"⚠️ {sensor.bateria:.0f}%"

            print(f"  {sensor.id:<12} {sensor.nombre:<20} {sensor.tipo.value[:13]:<15} {estado:<10} {bateria}")

        print("  " + "═" * 60)

    def mostrar_historial(self, ultimos: int = 20):
        """Muestra el historial de eventos."""
        print("\n  " + "═" * 60)
        print("           📋 HISTORIAL DE EVENTOS")
        print("  " + "═" * 60)

        eventos = self.eventos[-ultimos:]
        for evento in reversed(eventos):
            emoji = {
                'SISTEMA': '⚙️',
                'ARMADO': '🔒',
                'DESARMADO': '🔓',
                'INTRUSION': '🚨',
                'SEGURIDAD': '⚠️',
                'EMERGENCIA': '🆘',
                'USUARIO': '👤',
                'MANTENIMIENTO': '🔧',
                'COACCION': '🆘'
            }.get(evento.tipo, '📝')

            hora = evento.timestamp.strftime("%H:%M:%S")
            print(f"  {hora} {emoji} [{evento.tipo}] {evento.descripcion}")

        print("  " + "═" * 60)

    def menu_interactivo(self):
        """Menú interactivo del sistema."""
        while True:
            self.mostrar_estado()

            print("\n  OPCIONES:")
            print("  1. Armar (Total)")
            print("  2. Armar (Perimetral)")
            print("  3. Desarmar")
            print("  4. Ver sensores")
            print("  5. Ver historial")
            print("  6. Simular ciclo de monitoreo")
            print("  7. Salir")

            opcion = input("\n  Seleccione opción: ").strip()

            if opcion == "1":
                pin = input("  Ingrese PIN: ")
                self.armar(pin, "total")
            elif opcion == "2":
                pin = input("  Ingrese PIN: ")
                self.armar(pin, "perimetral")
            elif opcion == "3":
                pin = input("  Ingrese PIN: ")
                self.desarmar(pin)
            elif opcion == "4":
                self.mostrar_sensores()
            elif opcion == "5":
                self.mostrar_historial()
            elif opcion == "6":
                print("\n  Simulando monitoreo...")
                for _ in range(5):
                    alertas = self.ciclo_monitoreo()
                    if alertas:
                        for a in alertas:
                            print(f"    ⚠️ {a['sensor_nombre']}: {a['tipo']}")
                    time.sleep(0.5)
            elif opcion == "7":
                print("\n  ¡Hasta luego!")
                break

            input("\n  Presione Enter para continuar...")


# ============================================================================
# DEMOSTRACIÓN
# ============================================================================

if __name__ == "__main__":
    print("="*70)
    print("      PROYECTO COMPLETO: SISTEMA DE ALARMA INTELIGENTE")
    print("="*70)

    # Crear sistema
    sistema = SistemaAlarma("Mi Casa")

    # Demostración automática
    print("\n--- DEMOSTRACIÓN AUTOMÁTICA ---\n")

    # Mostrar estado inicial
    sistema.mostrar_estado()

    # Armar sistema
    print("\n--- Armando sistema ---")
    sistema.armar("1234", "total")

    # Mostrar sensores
    sistema.mostrar_sensores()

    # Simular monitoreo
    print("\n--- Simulando monitoreo (5 ciclos) ---")
    for i in range(5):
        alertas = sistema.ciclo_monitoreo()
        if alertas:
            print(f"  Ciclo {i+1}: {len(alertas)} alertas detectadas")
        else:
            print(f"  Ciclo {i+1}: Sin alertas")
        time.sleep(0.3)

    # Mostrar historial
    sistema.mostrar_historial(10)

    # Desarmar
    print("\n--- Desarmando sistema ---")
    sistema.desarmar("1234")

    # Estado final
    sistema.mostrar_estado()

    print("\n" + "="*70)
    print("Para usar el menú interactivo, descomenta la siguiente línea:")
    print("# sistema.menu_interactivo()")
    print("="*70)
