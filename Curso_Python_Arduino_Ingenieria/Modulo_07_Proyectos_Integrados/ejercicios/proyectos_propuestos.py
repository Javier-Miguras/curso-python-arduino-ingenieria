"""
================================================================================
MÓDULO 7: PROYECTOS INTEGRADOS
PROYECTOS PROPUESTOS PARA DESARROLLO
================================================================================
Universidad - Ingeniería 1er Año
================================================================================

Estos proyectos están diseñados para ser desarrollados por los estudiantes
como proyectos finales del curso.
================================================================================
"""

# ============================================================================
# PROYECTO A: SISTEMA DE ALARMA INTELIGENTE
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de alarma para el hogar con múltiples sensores y notificaciones.

COMPONENTES SUGERIDOS:
- Arduino Uno/Mega
- Sensor PIR (movimiento)
- Sensor magnético (puerta/ventana)
- Sensor de humo MQ-2
- Buzzer/Sirena
- Módulo WiFi ESP8266 (opcional)
- Teclado 4x4

FUNCIONALIDADES REQUERIDAS:
1. Armar/desarmar con código PIN
2. Detectar movimiento, apertura de puertas, humo
3. Activar alarma sonora
4. Registrar eventos con timestamp
5. Modo nocturno (solo sensores de puertas)
6. Zona de exclusión (PIR desactivado en ciertas áreas)

ENTREGABLES:
- Código Python para interfaz de control
- Código Arduino para sensores
- Diagrama de conexiones
- Manual de usuario
- Video demostrativo

RÚBRICA:
- Funcionalidad básica: 40%
- Interfaz de usuario: 20%
- Manejo de errores: 15%
- Documentación: 15%
- Creatividad/extras: 10%
"""

# Estructura base del proyecto
class SistemaAlarma:
    """
    TODO: Implementar sistema de alarma

    Métodos requeridos:
    - __init__(): Inicializar sensores y estados
    - armar(codigo): Armar el sistema
    - desarmar(codigo): Desarmar el sistema
    - verificar_sensores(): Revisar estado de sensores
    - activar_alarma(): Activar sirena
    - desactivar_alarma(): Desactivar sirena
    - registrar_evento(tipo, sensor): Guardar evento
    - generar_reporte(fecha): Mostrar eventos del día
    """
    pass


# ============================================================================
# PROYECTO B: ROBOT SEGUIDOR DE LÍNEA CON TELEMETRÍA
# ============================================================================
"""
DESCRIPCIÓN:
Robot autónomo que sigue una línea negra y envía telemetría a la PC.

COMPONENTES SUGERIDOS:
- Arduino Uno
- Sensores IR (2-5 unidades)
- Driver de motores L298N
- Motores DC
- Módulo Bluetooth HC-05
- Batería LiPo

FUNCIONALIDADES REQUERIDAS:
1. Seguir línea negra de forma autónoma
2. Detectar y manejar intersecciones
3. Enviar telemetría en tiempo real (velocidad, sensores)
4. Control manual desde PC
5. Ajuste de velocidad por PID
6. Registro de recorrido

ENTREGABLES:
- Código Python para interfaz de control
- Código Arduino para robot
- Diseño del chasis (opcional)
- Gráficos de telemetría
- Análisis de rendimiento

RÚBRICA:
- Seguimiento de línea: 35%
- Telemetría: 25%
- Control manual: 15%
- Documentación: 15%
- Presentación: 10%
"""

class RobotSeguidor:
    """
    TODO: Implementar robot seguidor de línea

    Atributos:
    - sensores: Lista de valores de sensores IR
    - velocidad_izq: Velocidad motor izquierdo
    - velocidad_der: Velocidad motor derecho
    - kp, ki, kd: Constantes PID

    Métodos:
    - conectar_bluetooth(): Establecer conexión
    - leer_sensores(): Obtener valores de sensores
    - calcular_pid(): Calcular corrección
    - enviar_comando(velocidad_izq, velocidad_der): Controlar motores
    - recibir_telemetria(): Obtener datos del robot
    - graficar_recorrido(): Mostrar gráfico del recorrido
    """
    pass


# ============================================================================
# PROYECTO C: INVERNADERO INTELIGENTE
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de control automático para invernadero con múltiples parámetros.

COMPONENTES SUGERIDOS:
- Arduino Mega
- DHT22 (temperatura/humedad ambiente)
- Sensor humedad de suelo
- Sensor de luz LDR
- Bomba de agua (mini)
- Ventilador
- Luces LED grow
- Servos para ventanas
- Display LCD

FUNCIONALIDADES REQUERIDAS:
1. Monitoreo continuo de condiciones
2. Control automático de:
   - Riego según humedad del suelo
   - Ventilación según temperatura
   - Iluminación según hora y luz natural
3. Perfiles de cultivo predefinidos
4. Alertas por condiciones extremas
5. Registro histórico de datos
6. Interfaz gráfica en PC

ENTREGABLES:
- Sistema completo funcional
- Base de datos de condiciones
- Gráficos históricos
- Documentación técnica
- Perfil de al menos 3 cultivos

RÚBRICA:
- Control automático: 35%
- Interfaz de usuario: 20%
- Almacenamiento de datos: 15%
- Documentación: 15%
- Innovación: 15%
"""

class Invernadero:
    """
    TODO: Implementar sistema de invernadero

    Clases relacionadas:
    - SensorAmbiente: Lectura de temperatura, humedad, luz
    - SistemRiego: Control de bomba y humedad
    - SistemaVentilacion: Control de ventiladores y ventanas
    - SistemaIluminacion: Control de LEDs
    - PerfilCultivo: Parámetros ideales para cada planta

    Métodos principales:
    - inicializar(): Configurar todos los sensores
    - ciclo_control(): Ejecutar un ciclo de control
    - aplicar_perfil(cultivo): Cargar configuración de cultivo
    - generar_graficos(): Mostrar históricos
    - exportar_datos(formato): Guardar datos en CSV/JSON
    """
    pass


# ============================================================================
# PROYECTO D: ESTACIÓN DE CARGA SOLAR
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de monitoreo y control para panel solar con seguimiento.

COMPONENTES SUGERIDOS:
- Arduino Uno
- Panel solar pequeño
- LDRs para seguimiento solar
- Servos para orientación
- Sensor de corriente ACS712
- Sensor de voltaje
- Módulo cargador de batería
- Display OLED

FUNCIONALIDADES REQUERIDAS:
1. Seguimiento solar con 2 ejes
2. Medición de potencia generada
3. Control de carga de batería
4. Cálculo de eficiencia
5. Modo manual/automático
6. Registro de producción diaria

ENTREGABLES:
- Sistema de seguimiento funcional
- Gráficos de producción
- Análisis de eficiencia
- Comparativa con panel fijo
- Documentación completa

RÚBRICA:
- Seguimiento solar: 30%
- Mediciones: 25%
- Análisis de datos: 20%
- Documentación: 15%
- Presentación: 10%
"""

class EstacionSolar:
    """
    TODO: Implementar estación de carga solar

    Métodos:
    - leer_ldrs(): Obtener valores de sensores de luz
    - calcular_posicion(): Determinar orientación óptima
    - mover_servos(azimut, elevacion): Orientar panel
    - leer_potencia(): Medir voltaje y corriente
    - calcular_eficiencia(): Comparar con valor teórico
    - registrar_produccion(): Guardar datos
    - modo_seguimiento(): Algoritmo de seguimiento
    """
    pass


# ============================================================================
# PROYECTO E: SISTEMA DOMÓTICO BÁSICO
# ============================================================================
"""
DESCRIPCIÓN:
Sistema de automatización del hogar controlado por voz y/o app.

COMPONENTES SUGERIDOS:
- Arduino Mega + ESP8266
- Relés (4-8 canales)
- Sensores de temperatura
- Sensores de movimiento
- Sensor de luz
- Display LCD/OLED
- Módulo de voz (opcional)

FUNCIONALIDADES REQUERIDAS:
1. Control de luces y enchufes
2. Programación horaria
3. Automatización por sensores:
   - Luz automática por movimiento
   - Ajuste de iluminación por luz natural
4. Control remoto desde PC
5. Escenas predefinidas (Cine, Noche, etc.)
6. Registro de consumo por dispositivo

ENTREGABLES:
- Sistema funcional con al menos 4 dispositivos
- Interfaz de control en PC
- Programación de escenas
- Manual de instalación
- Demostración en video

RÚBRICA:
- Control de dispositivos: 30%
- Automatización: 25%
- Interfaz: 20%
- Documentación: 15%
- Extras: 10%
"""

class SistemaDomotico:
    """
    TODO: Implementar sistema domótico

    Clases:
    - Dispositivo: Clase base para dispositivos
    - Luz(Dispositivo): Control de iluminación
    - Enchufe(Dispositivo): Control de enchufes
    - Escena: Configuración predefinida de dispositivos
    - Regla: Automatización por condiciones

    Métodos:
    - agregar_dispositivo(dispositivo): Registrar dispositivo
    - control_dispositivo(id, accion): Controlar dispositivo
    - crear_escena(nombre, configuracion): Nueva escena
    - activar_escena(nombre): Aplicar escena
    - agregar_regla(condicion, acciones): Nueva automatización
    - verificar_reglas(): Evaluar y ejecutar reglas
    """
    pass


# ============================================================================
# LINEAMIENTOS GENERALES
# ============================================================================
"""
PARA TODOS LOS PROYECTOS:

1. METODOLOGÍA:
   - Planificación inicial (1 semana)
   - Desarrollo iterativo (3-4 semanas)
   - Pruebas y ajustes (1 semana)
   - Documentación final (1 semana)

2. DOCUMENTACIÓN REQUERIDA:
   - README con descripción general
   - Diagrama de conexiones (Fritzing o similar)
   - Diagrama de clases UML
   - Manual de usuario
   - Código comentado

3. PRESENTACIÓN:
   - Demo en vivo (10 minutos)
   - Presentación de slides (5 minutos)
   - Sesión de preguntas (5 minutos)

4. TRABAJO EN EQUIPO:
   - Equipos de 2-3 personas
   - Cada integrante debe demostrar conocimiento de todo el sistema
   - Control de versiones con Git

5. RECURSOS ADICIONALES:
   - Tinkercad para simulación
   - Fritzing para diagramas
   - GitHub para control de versiones
   - Discord/Slack para comunicación

6. FECHAS IMPORTANTES:
   - Propuesta: Semana 1
   - Avance 1 (diseño): Semana 2
   - Avance 2 (prototipo): Semana 4
   - Entrega final: Semana 6
   - Presentaciones: Semana 7
"""

print("="*60)
print("PROYECTOS PROPUESTOS - MÓDULO 7")
print("="*60)
print("""
Proyectos disponibles:
A. Sistema de Alarma Inteligente
B. Robot Seguidor de Línea con Telemetría
C. Invernadero Inteligente
D. Estación de Carga Solar
E. Sistema Domótico Básico

Consulta los detalles de cada proyecto en este archivo.
Selecciona uno y comienza tu desarrollo.

¡Éxito en tu proyecto final!
""")
