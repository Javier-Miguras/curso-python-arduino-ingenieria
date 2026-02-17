"""
================================================================================
MÓDULO 7: PROYECTOS INTEGRADOS
SOLUCIÓN COMPLETA: SISTEMA DOMÓTICO
================================================================================
Universidad - Ingeniería 1er Año
================================================================================

Este es un ejemplo completo del Proyecto E: Sistema Domótico Básico.
Incluye control de luces, enchufes, automatizaciones y escenas.
================================================================================
"""

import random
import time
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Callable
from enum import Enum
from dataclasses import dataclass, field
from abc import ABC, abstractmethod

# ============================================================================
# ENUMERACIONES
# ============================================================================

class TipoDispositivo(Enum):
    LUZ = "Luz"
    ENCHUFE = "Enchufe"
    TERMOSTATO = "Termostato"
    PERSIANA = "Persiana"
    VENTILADOR = "Ventilador"


class EstadoDispositivo(Enum):
    APAGADO = 0
    ENCENDIDO = 1


# ============================================================================
# CLASES BASE
# ============================================================================

class Dispositivo(ABC):
    """Clase base para todos los dispositivos domóticos."""

    _id_counter = 0

    def __init__(self, nombre: str, habitacion: str, tipo: TipoDispositivo):
        Dispositivo._id_counter += 1
        self.id = f"DEV_{Dispositivo._id_counter:03d}"
        self.nombre = nombre
        self.habitacion = habitacion
        self.tipo = tipo
        self.estado = EstadoDispositivo.APAGADO
        self.consumo_watts = 0
        self.horas_uso = 0.0
        self.ultimo_cambio = datetime.now()

    @abstractmethod
    def encender(self):
        """Enciende el dispositivo."""
        pass

    @abstractmethod
    def apagar(self):
        """Apaga el dispositivo."""
        pass

    def toggle(self):
        """Alterna el estado del dispositivo."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            self.apagar()
        else:
            self.encender()

    def _actualizar_uso(self):
        """Actualiza las horas de uso."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            ahora = datetime.now()
            delta = (ahora - self.ultimo_cambio).total_seconds() / 3600
            self.horas_uso += delta
        self.ultimo_cambio = datetime.now()

    def consumo_actual(self) -> float:
        """Retorna el consumo actual en watts."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            return self.consumo_watts
        return 0


class Luz(Dispositivo):
    """Dispositivo de iluminación con control de brillo."""

    def __init__(self, nombre: str, habitacion: str, watts: int = 10):
        super().__init__(nombre, habitacion, TipoDispositivo.LUZ)
        self.consumo_watts = watts
        self.brillo = 0  # 0-100%
        self.color_temp = 4000  # Kelvin (2700=cálido, 6500=frío)

    def encender(self, brillo: int = 100):
        """Enciende la luz con brillo especificado."""
        self._actualizar_uso()
        self.estado = EstadoDispositivo.ENCENDIDO
        self.brillo = max(1, min(100, brillo))
        print(f"  💡 {self.nombre}: ON ({self.brillo}%)")

    def apagar(self):
        """Apaga la luz."""
        self._actualizar_uso()
        self.estado = EstadoDispositivo.APAGADO
        self.brillo = 0
        print(f"  💡 {self.nombre}: OFF")

    def ajustar_brillo(self, brillo: int):
        """Ajusta el brillo sin cambiar el estado."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            self.brillo = max(1, min(100, brillo))
            print(f"  💡 {self.nombre}: Brillo {self.brillo}%")

    def consumo_actual(self) -> float:
        """Consumo proporcional al brillo."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            return self.consumo_watts * (self.brillo / 100)
        return 0


class Enchufe(Dispositivo):
    """Enchufe inteligente."""

    def __init__(self, nombre: str, habitacion: str, watts: int = 100):
        super().__init__(nombre, habitacion, TipoDispositivo.ENCHUFE)
        self.consumo_watts = watts
        self.bloqueado = False

    def encender(self):
        """Enciende el enchufe."""
        if self.bloqueado:
            print(f"  🔌 {self.nombre}: BLOQUEADO")
            return

        self._actualizar_uso()
        self.estado = EstadoDispositivo.ENCENDIDO
        print(f"  🔌 {self.nombre}: ON")

    def apagar(self):
        """Apaga el enchufe."""
        if self.bloqueado:
            print(f"  🔌 {self.nombre}: BLOQUEADO")
            return

        self._actualizar_uso()
        self.estado = EstadoDispositivo.APAGADO
        print(f"  🔌 {self.nombre}: OFF")

    def bloquear(self):
        """Bloquea el enchufe (seguridad infantil)."""
        self.bloqueado = True
        print(f"  🔒 {self.nombre}: Bloqueado")

    def desbloquear(self):
        """Desbloquea el enchufe."""
        self.bloqueado = False
        print(f"  🔓 {self.nombre}: Desbloqueado")


class Termostato(Dispositivo):
    """Control de climatización."""

    def __init__(self, nombre: str, habitacion: str):
        super().__init__(nombre, habitacion, TipoDispositivo.TERMOSTATO)
        self.consumo_watts = 2000
        self.temperatura_actual = 22.0
        self.temperatura_objetivo = 22.0
        self.modo = "AUTO"  # AUTO, CALOR, FRIO, OFF

    def encender(self):
        """Activa el termostato."""
        self._actualizar_uso()
        self.estado = EstadoDispositivo.ENCENDIDO
        print(f"  🌡️ {self.nombre}: ON - Objetivo: {self.temperatura_objetivo}°C")

    def apagar(self):
        """Desactiva el termostato."""
        self._actualizar_uso()
        self.estado = EstadoDispositivo.APAGADO
        print(f"  🌡️ {self.nombre}: OFF")

    def establecer_temperatura(self, temp: float):
        """Establece la temperatura objetivo."""
        self.temperatura_objetivo = max(16, min(30, temp))
        print(f"  🌡️ {self.nombre}: Objetivo {self.temperatura_objetivo}°C")

    def simular_temperatura(self):
        """Simula cambio de temperatura hacia el objetivo."""
        if self.estado == EstadoDispositivo.ENCENDIDO:
            diff = self.temperatura_objetivo - self.temperatura_actual
            self.temperatura_actual += diff * 0.1 + random.uniform(-0.2, 0.2)


class Persiana(Dispositivo):
    """Control de persianas motorizadas."""

    def __init__(self, nombre: str, habitacion: str):
        super().__init__(nombre, habitacion, TipoDispositivo.PERSIANA)
        self.consumo_watts = 50
        self.posicion = 100  # 0=cerrada, 100=abierta

    def encender(self):
        """Abre la persiana."""
        self.abrir()

    def apagar(self):
        """Cierra la persiana."""
        self.cerrar()

    def abrir(self, porcentaje: int = 100):
        """Abre la persiana al porcentaje indicado."""
        self.posicion = max(0, min(100, porcentaje))
        self.estado = EstadoDispositivo.ENCENDIDO if self.posicion > 0 else EstadoDispositivo.APAGADO
        print(f"  🪟 {self.nombre}: {self.posicion}% abierta")

    def cerrar(self):
        """Cierra la persiana completamente."""
        self.posicion = 0
        self.estado = EstadoDispositivo.APAGADO
        print(f"  🪟 {self.nombre}: Cerrada")


# ============================================================================
# ESCENAS Y AUTOMATIZACIONES
# ============================================================================

@dataclass
class Escena:
    """Configuración predefinida de dispositivos."""
    nombre: str
    descripcion: str
    acciones: List[Dict]  # [{'dispositivo_id': 'DEV_001', 'accion': 'encender', 'params': {...}}]


@dataclass
class Regla:
    """Regla de automatización."""
    nombre: str
    condicion: Callable[[], bool]
    acciones: List[Dict]
    activa: bool = True
    ultima_ejecucion: Optional[datetime] = None
    cooldown: int = 60  # segundos entre ejecuciones


# ============================================================================
# SISTEMA DOMÓTICO PRINCIPAL
# ============================================================================

class SistemaDomotico:
    """Sistema central de domótica."""

    def __init__(self, nombre: str = "Mi Casa Inteligente"):
        self.nombre = nombre
        self.dispositivos: Dict[str, Dispositivo] = {}
        self.habitaciones: Dict[str, List[str]] = {}  # habitacion -> lista de IDs
        self.escenas: Dict[str, Escena] = {}
        self.reglas: List[Regla] = []
        self.historial: List[Dict] = []

        # Sensores virtuales
        self.luz_exterior = 50  # 0-100%
        self.hora_simulada = datetime.now()
        self.temperatura_exterior = 22.0
        self.presencia_detectada = False

        # Inicializar sistema de demostración
        self._inicializar_demo()

    def _inicializar_demo(self):
        """Crea dispositivos de demostración."""
        # Sala de estar
        self.agregar_dispositivo(Luz("Lámpara Principal", "Sala", 60))
        self.agregar_dispositivo(Luz("Luz Ambiental", "Sala", 20))
        self.agregar_dispositivo(Enchufe("TV", "Sala", 150))
        self.agregar_dispositivo(Persiana("Persiana Sala", "Sala"))

        # Cocina
        self.agregar_dispositivo(Luz("Luz Cocina", "Cocina", 40))
        self.agregar_dispositivo(Enchufe("Cafetera", "Cocina", 800))

        # Dormitorio
        self.agregar_dispositivo(Luz("Luz Dormitorio", "Dormitorio", 30))
        self.agregar_dispositivo(Luz("Lámpara Mesita", "Dormitorio", 10))
        self.agregar_dispositivo(Persiana("Persiana Dormitorio", "Dormitorio"))

        # Climatización
        self.agregar_dispositivo(Termostato("Termostato Principal", "General"))

        # Crear escenas predefinidas
        self._crear_escenas_predefinidas()

        # Crear reglas de automatización
        self._crear_reglas_automaticas()

    def _crear_escenas_predefinidas(self):
        """Crea las escenas predefinidas del sistema."""
        # Escena: Buenos días
        self.escenas["buenos_dias"] = Escena(
            nombre="Buenos Días",
            descripcion="Abrir persianas, encender luces suaves",
            acciones=[
                {'dispositivo': 'Persiana Sala', 'accion': 'abrir', 'params': {'porcentaje': 80}},
                {'dispositivo': 'Persiana Dormitorio', 'accion': 'abrir', 'params': {'porcentaje': 60}},
                {'dispositivo': 'Luz Cocina', 'accion': 'encender', 'params': {'brillo': 70}},
                {'dispositivo': 'Cafetera', 'accion': 'encender', 'params': {}}
            ]
        )

        # Escena: Cine
        self.escenas["cine"] = Escena(
            nombre="Modo Cine",
            descripcion="Atenuar luces, cerrar persianas",
            acciones=[
                {'dispositivo': 'Persiana Sala', 'accion': 'cerrar', 'params': {}},
                {'dispositivo': 'Lámpara Principal', 'accion': 'apagar', 'params': {}},
                {'dispositivo': 'Luz Ambiental', 'accion': 'encender', 'params': {'brillo': 20}},
                {'dispositivo': 'TV', 'accion': 'encender', 'params': {}}
            ]
        )

        # Escena: Buenas noches
        self.escenas["buenas_noches"] = Escena(
            nombre="Buenas Noches",
            descripcion="Apagar todo, cerrar persianas",
            acciones=[
                {'dispositivo': 'ALL_LUCES', 'accion': 'apagar', 'params': {}},
                {'dispositivo': 'ALL_PERSIANAS', 'accion': 'cerrar', 'params': {}},
                {'dispositivo': 'TV', 'accion': 'apagar', 'params': {}},
                {'dispositivo': 'Cafetera', 'accion': 'apagar', 'params': {}}
            ]
        )

        # Escena: Ausente
        self.escenas["ausente"] = Escena(
            nombre="Modo Ausente",
            descripcion="Simular presencia, reducir climatización",
            acciones=[
                {'dispositivo': 'ALL_LUCES', 'accion': 'apagar', 'params': {}},
                {'dispositivo': 'ALL_ENCHUFES', 'accion': 'apagar', 'params': {}},
                {'dispositivo': 'Termostato Principal', 'accion': 'establecer_temperatura', 'params': {'temp': 18}}
            ]
        )

    def _crear_reglas_automaticas(self):
        """Crea las reglas de automatización."""
        # Regla: Encender luz al oscurecer
        self.reglas.append(Regla(
            nombre="Luz automática al atardecer",
            condicion=lambda: self.luz_exterior < 30 and 17 <= self.hora_simulada.hour < 23,
            acciones=[
                {'dispositivo': 'Lámpara Principal', 'accion': 'encender', 'params': {'brillo': 70}}
            ]
        ))

        # Regla: Cerrar persianas de noche
        self.reglas.append(Regla(
            nombre="Cerrar persianas de noche",
            condicion=lambda: self.hora_simulada.hour >= 22 or self.hora_simulada.hour < 6,
            acciones=[
                {'dispositivo': 'ALL_PERSIANAS', 'accion': 'cerrar', 'params': {}}
            ],
            cooldown=3600
        ))

    # ========================================================================
    # GESTIÓN DE DISPOSITIVOS
    # ========================================================================

    def agregar_dispositivo(self, dispositivo: Dispositivo):
        """Agrega un dispositivo al sistema."""
        self.dispositivos[dispositivo.id] = dispositivo

        # Agregar a la habitación
        if dispositivo.habitacion not in self.habitaciones:
            self.habitaciones[dispositivo.habitacion] = []
        self.habitaciones[dispositivo.habitacion].append(dispositivo.id)

        self._registrar_evento("DISPOSITIVO", f"Agregado: {dispositivo.nombre}")

    def obtener_dispositivo_por_nombre(self, nombre: str) -> Optional[Dispositivo]:
        """Busca un dispositivo por nombre."""
        for disp in self.dispositivos.values():
            if disp.nombre == nombre:
                return disp
        return None

    def obtener_dispositivos_por_tipo(self, tipo: TipoDispositivo) -> List[Dispositivo]:
        """Retorna todos los dispositivos de un tipo."""
        return [d for d in self.dispositivos.values() if d.tipo == tipo]

    def controlar(self, nombre_dispositivo: str, accion: str, **params):
        """Controla un dispositivo por nombre."""
        # Manejar grupos especiales
        if nombre_dispositivo.startswith("ALL_"):
            grupo = nombre_dispositivo[4:]
            self._controlar_grupo(grupo, accion, **params)
            return

        dispositivo = self.obtener_dispositivo_por_nombre(nombre_dispositivo)
        if not dispositivo:
            print(f"  ❌ Dispositivo '{nombre_dispositivo}' no encontrado")
            return

        if hasattr(dispositivo, accion):
            metodo = getattr(dispositivo, accion)
            metodo(**params) if params else metodo()
            self._registrar_evento("CONTROL", f"{nombre_dispositivo}: {accion}")

    def _controlar_grupo(self, grupo: str, accion: str, **params):
        """Controla un grupo de dispositivos."""
        tipo_map = {
            "LUCES": TipoDispositivo.LUZ,
            "ENCHUFES": TipoDispositivo.ENCHUFE,
            "PERSIANAS": TipoDispositivo.PERSIANA
        }

        if grupo not in tipo_map:
            return

        dispositivos = self.obtener_dispositivos_por_tipo(tipo_map[grupo])
        for disp in dispositivos:
            if hasattr(disp, accion):
                metodo = getattr(disp, accion)
                metodo(**params) if params else metodo()

    # ========================================================================
    # ESCENAS
    # ========================================================================

    def activar_escena(self, nombre_escena: str):
        """Activa una escena predefinida."""
        if nombre_escena not in self.escenas:
            print(f"  ❌ Escena '{nombre_escena}' no encontrada")
            return

        escena = self.escenas[nombre_escena]
        print(f"\n  🎬 Activando escena: {escena.nombre}")
        print(f"     {escena.descripcion}")
        print("  " + "─" * 40)

        for accion in escena.acciones:
            self.controlar(
                accion['dispositivo'],
                accion['accion'],
                **accion.get('params', {})
            )

        self._registrar_evento("ESCENA", f"Activada: {escena.nombre}")

    # ========================================================================
    # AUTOMATIZACIONES
    # ========================================================================

    def verificar_reglas(self):
        """Verifica y ejecuta las reglas de automatización."""
        ahora = datetime.now()

        for regla in self.reglas:
            if not regla.activa:
                continue

            # Verificar cooldown
            if regla.ultima_ejecucion:
                segundos = (ahora - regla.ultima_ejecucion).total_seconds()
                if segundos < regla.cooldown:
                    continue

            # Verificar condición
            try:
                if regla.condicion():
                    print(f"\n  ⚡ Regla activada: {regla.nombre}")
                    for accion in regla.acciones:
                        self.controlar(
                            accion['dispositivo'],
                            accion['accion'],
                            **accion.get('params', {})
                        )
                    regla.ultima_ejecucion = ahora
                    self._registrar_evento("AUTOMATIZACION", f"Ejecutada: {regla.nombre}")
            except Exception as e:
                print(f"  ❌ Error en regla {regla.nombre}: {e}")

    # ========================================================================
    # MONITOREO Y ESTADÍSTICAS
    # ========================================================================

    def consumo_total(self) -> float:
        """Calcula el consumo total actual en watts."""
        return sum(d.consumo_actual() for d in self.dispositivos.values())

    def consumo_por_habitacion(self) -> Dict[str, float]:
        """Calcula el consumo por habitación."""
        consumos = {}
        for habitacion, ids in self.habitaciones.items():
            consumo = sum(self.dispositivos[id].consumo_actual() for id in ids)
            consumos[habitacion] = consumo
        return consumos

    def _registrar_evento(self, tipo: str, descripcion: str):
        """Registra un evento en el historial."""
        self.historial.append({
            'timestamp': datetime.now(),
            'tipo': tipo,
            'descripcion': descripcion
        })

    # ========================================================================
    # INTERFAZ
    # ========================================================================

    def mostrar_dashboard(self):
        """Muestra el dashboard del sistema."""
        print("\n  " + "═" * 65)
        print(f"           🏠 {self.nombre.upper()}")
        print("  " + "═" * 65)

        # Hora y condiciones
        print(f"  🕐 {self.hora_simulada.strftime('%H:%M')} | "
              f"☀️ Luz: {self.luz_exterior}% | "
              f"🌡️ Exterior: {self.temperatura_exterior}°C")
        print("  " + "─" * 65)

        # Dispositivos por habitación
        for habitacion, ids in self.habitaciones.items():
            print(f"\n  📍 {habitacion}")
            for id in ids:
                disp = self.dispositivos[id]
                estado = "🟢" if disp.estado == EstadoDispositivo.ENCENDIDO else "⚫"

                info_extra = ""
                if isinstance(disp, Luz) and disp.estado == EstadoDispositivo.ENCENDIDO:
                    info_extra = f" ({disp.brillo}%)"
                elif isinstance(disp, Termostato):
                    info_extra = f" ({disp.temperatura_actual:.1f}°C → {disp.temperatura_objetivo}°C)"
                elif isinstance(disp, Persiana):
                    info_extra = f" ({disp.posicion}% abierta)"

                print(f"     {estado} {disp.nombre}{info_extra}")

        # Consumo
        print("\n  " + "─" * 65)
        print(f"  ⚡ Consumo actual: {self.consumo_total():.0f}W")

        consumos = self.consumo_por_habitacion()
        for hab, consumo in consumos.items():
            if consumo > 0:
                print(f"     • {hab}: {consumo:.0f}W")

        print("  " + "═" * 65)

    def mostrar_escenas(self):
        """Muestra las escenas disponibles."""
        print("\n  " + "═" * 50)
        print("           🎬 ESCENAS DISPONIBLES")
        print("  " + "═" * 50)

        for nombre, escena in self.escenas.items():
            print(f"\n  • {escena.nombre} ({nombre})")
            print(f"    {escena.descripcion}")

        print("  " + "═" * 50)

    def mostrar_reglas(self):
        """Muestra las reglas de automatización."""
        print("\n  " + "═" * 50)
        print("           ⚡ REGLAS DE AUTOMATIZACIÓN")
        print("  " + "═" * 50)

        for regla in self.reglas:
            estado = "✓" if regla.activa else "✗"
            print(f"\n  {estado} {regla.nombre}")
            if regla.ultima_ejecucion:
                print(f"    Última ejecución: {regla.ultima_ejecucion.strftime('%H:%M:%S')}")

        print("  " + "═" * 50)

    def menu_interactivo(self):
        """Menú interactivo del sistema."""
        while True:
            self.mostrar_dashboard()

            print("\n  OPCIONES:")
            print("  1. Controlar dispositivo")
            print("  2. Activar escena")
            print("  3. Ver escenas disponibles")
            print("  4. Ver reglas")
            print("  5. Simular paso de tiempo")
            print("  6. Salir")

            opcion = input("\n  Seleccione opción: ").strip()

            if opcion == "1":
                self._menu_control_dispositivo()
            elif opcion == "2":
                self._menu_activar_escena()
            elif opcion == "3":
                self.mostrar_escenas()
            elif opcion == "4":
                self.mostrar_reglas()
            elif opcion == "5":
                self._simular_tiempo()
            elif opcion == "6":
                print("\n  ¡Hasta luego!")
                break

            input("\n  Presione Enter para continuar...")

    def _menu_control_dispositivo(self):
        """Submenú para controlar dispositivos."""
        print("\n  Dispositivos disponibles:")
        for id, disp in self.dispositivos.items():
            print(f"    {disp.nombre} ({disp.tipo.value})")

        nombre = input("\n  Nombre del dispositivo: ").strip()
        accion = input("  Acción (encender/apagar/toggle): ").strip()

        self.controlar(nombre, accion)

    def _menu_activar_escena(self):
        """Submenú para activar escenas."""
        print("\n  Escenas disponibles:")
        for nombre in self.escenas.keys():
            print(f"    • {nombre}")

        nombre = input("\n  Nombre de la escena: ").strip()
        self.activar_escena(nombre)

    def _simular_tiempo(self):
        """Simula el paso del tiempo."""
        print("\n  ⏱️ Simulando paso del tiempo...")

        # Avanzar 1 hora
        self.hora_simulada += timedelta(hours=1)

        # Actualizar luz exterior según hora
        hora = self.hora_simulada.hour
        if 6 <= hora < 8:
            self.luz_exterior = (hora - 6) * 40
        elif 8 <= hora < 18:
            self.luz_exterior = 80 + random.randint(-10, 10)
        elif 18 <= hora < 21:
            self.luz_exterior = max(0, 80 - (hora - 18) * 25)
        else:
            self.luz_exterior = 0

        # Verificar reglas
        self.verificar_reglas()

        print(f"  Nueva hora: {self.hora_simulada.strftime('%H:%M')}")
        print(f"  Luz exterior: {self.luz_exterior}%")


# ============================================================================
# DEMOSTRACIÓN
# ============================================================================

if __name__ == "__main__":
    print("="*70)
    print("         PROYECTO COMPLETO: SISTEMA DOMÓTICO")
    print("="*70)

    # Crear sistema
    casa = SistemaDomotico("Mi Casa Inteligente")

    # Demostración automática
    print("\n--- DEMOSTRACIÓN AUTOMÁTICA ---\n")

    # Estado inicial
    casa.mostrar_dashboard()

    # Activar escena buenos días
    print("\n--- Escena: Buenos Días ---")
    casa.activar_escena("buenos_dias")

    time.sleep(1)
    casa.mostrar_dashboard()

    # Activar escena cine
    print("\n--- Escena: Cine ---")
    casa.activar_escena("cine")

    time.sleep(1)
    casa.mostrar_dashboard()

    # Control individual
    print("\n--- Control Individual ---")
    casa.controlar("Luz Dormitorio", "encender", brillo=50)
    casa.controlar("Termostato Principal", "encender")
    casa.controlar("Termostato Principal", "establecer_temperatura", temp=24)

    time.sleep(1)
    casa.mostrar_dashboard()

    # Escena buenas noches
    print("\n--- Escena: Buenas Noches ---")
    casa.activar_escena("buenas_noches")

    casa.mostrar_dashboard()

    print("\n" + "="*70)
    print("Para usar el menú interactivo, ejecute:")
    print("  casa.menu_interactivo()")
    print("="*70)
