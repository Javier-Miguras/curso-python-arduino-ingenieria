/*
================================================================================
CÓDIGO ARDUINO PARA EL MÓDULO 6
Curso: Python y Arduino para Ingeniería
================================================================================

Este archivo contiene diferentes ejemplos de código Arduino para usar
con los programas Python del curso.

INSTRUCCIONES:
1. Abre Arduino IDE
2. Copia el código del ejemplo que necesites
3. Selecciona tu placa (Arduino UNO)
4. Selecciona el puerto COM correcto
5. Carga el código en Arduino
6. Ejecuta el programa Python correspondiente

================================================================================
*/

// ============================================================================
// EJEMPLO 1: CONTROL BÁSICO DE LED
// ============================================================================
// Uso: Enviar 'H' para encender, 'L' para apagar

/*
const int ledPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  Serial.println("Sistema listo");
}

void loop() {
  if (Serial.available() > 0) {
    char comando = Serial.read();

    if (comando == 'H') {
      digitalWrite(ledPin, HIGH);
      Serial.println("LED:ON");
    }
    else if (comando == 'L') {
      digitalWrite(ledPin, LOW);
      Serial.println("LED:OFF");
    }
  }
}
*/

// ============================================================================
// EJEMPLO 2: LECTURA DE SENSOR ANALÓGICO
// ============================================================================
// Envía lecturas del sensor cada 100ms

/*
const int sensorPin = A0;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int valorSensor = analogRead(sensorPin);
  float voltaje = valorSensor * (5.0 / 1023.0);

  Serial.print("SENSOR:");
  Serial.print(valorSensor);
  Serial.print(",VOLTAJE:");
  Serial.println(voltaje);

  delay(100);
}
*/

// ============================================================================
// EJEMPLO 3: MÚLTIPLES SENSORES
// ============================================================================
// Lee temperatura (LM35), luz (LDR) y potenciómetro

/*
const int pinTemp = A0;    // LM35
const int pinLuz = A1;     // LDR
const int pinPot = A2;     // Potenciómetro

void setup() {
  Serial.begin(9600);
}

void loop() {
  int temp = analogRead(pinTemp);
  int luz = analogRead(pinLuz);
  int pot = analogRead(pinPot);

  // Enviar en formato CSV
  Serial.print(temp);
  Serial.print(",");
  Serial.print(luz);
  Serial.print(",");
  Serial.println(pot);

  delay(100);
}
*/

// ============================================================================
// EJEMPLO 4: CONTROL PWM
// ============================================================================
// Recibe valor 0-255 para control de brillo

/*
const int ledPWM = 9;  // Pin PWM

void setup() {
  Serial.begin(9600);
  pinMode(ledPWM, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    int valor = Serial.parseInt();

    if (valor >= 0 && valor <= 255) {
      analogWrite(ledPWM, valor);
      Serial.print("PWM:");
      Serial.println(valor);
    }
  }
}
*/

// ============================================================================
// EJEMPLO 5: CONTROL DE SERVO
// ============================================================================
// Recibe ángulo 0-180 para posicionar servo

/*
#include <Servo.h>

Servo miServo;
const int servoPin = 9;

void setup() {
  Serial.begin(9600);
  miServo.attach(servoPin);
  miServo.write(90);  // Posición inicial
}

void loop() {
  if (Serial.available() > 0) {
    int angulo = Serial.parseInt();

    if (angulo >= 0 && angulo <= 180) {
      miServo.write(angulo);
      Serial.print("SERVO:");
      Serial.println(angulo);
    }
  }
}
*/

// ============================================================================
// EJEMPLO 6: SISTEMA COMPLETO (LED + SENSOR + PWM)
// ============================================================================
// Comandos: LED:ON, LED:OFF, PWM:xxx, READ

/*
const int ledPin = 13;
const int ledPWM = 9;
const int sensorPin = A0;

String comando = "";

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  pinMode(ledPWM, OUTPUT);
  Serial.println("READY");
}

void loop() {
  if (Serial.available() > 0) {
    comando = Serial.readStringUntil('\n');
    comando.trim();

    if (comando == "LED:ON") {
      digitalWrite(ledPin, HIGH);
      Serial.println("OK:LED_ON");
    }
    else if (comando == "LED:OFF") {
      digitalWrite(ledPin, LOW);
      Serial.println("OK:LED_OFF");
    }
    else if (comando.startsWith("PWM:")) {
      int valor = comando.substring(4).toInt();
      analogWrite(ledPWM, constrain(valor, 0, 255));
      Serial.print("OK:PWM_");
      Serial.println(valor);
    }
    else if (comando == "READ") {
      int valor = analogRead(sensorPin);
      Serial.print("DATA:");
      Serial.println(valor);
    }
    else {
      Serial.println("ERROR:UNKNOWN_CMD");
    }
  }
}
*/

// ============================================================================
// EJEMPLO 7: SEMÁFORO
// ============================================================================
// Comandos: ROJO, AMARILLO, VERDE, AUTO (ciclo automático)

/*
const int ledRojo = 11;
const int ledAmarillo = 10;
const int ledVerde = 9;
bool modoAuto = false;

void setup() {
  Serial.begin(9600);
  pinMode(ledRojo, OUTPUT);
  pinMode(ledAmarillo, OUTPUT);
  pinMode(ledVerde, OUTPUT);
  apagarTodos();
}

void apagarTodos() {
  digitalWrite(ledRojo, LOW);
  digitalWrite(ledAmarillo, LOW);
  digitalWrite(ledVerde, LOW);
}

void loop() {
  if (Serial.available() > 0) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();

    modoAuto = false;
    apagarTodos();

    if (cmd == "ROJO") {
      digitalWrite(ledRojo, HIGH);
      Serial.println("OK:ROJO");
    }
    else if (cmd == "AMARILLO") {
      digitalWrite(ledAmarillo, HIGH);
      Serial.println("OK:AMARILLO");
    }
    else if (cmd == "VERDE") {
      digitalWrite(ledVerde, HIGH);
      Serial.println("OK:VERDE");
    }
    else if (cmd == "AUTO") {
      modoAuto = true;
      Serial.println("OK:AUTO");
    }
    else if (cmd == "OFF") {
      Serial.println("OK:OFF");
    }
  }

  if (modoAuto) {
    cicloSemaforo();
  }
}

void cicloSemaforo() {
  apagarTodos();
  digitalWrite(ledVerde, HIGH);
  Serial.println("AUTO:VERDE");
  delay(3000);

  apagarTodos();
  digitalWrite(ledAmarillo, HIGH);
  Serial.println("AUTO:AMARILLO");
  delay(1000);

  apagarTodos();
  digitalWrite(ledRojo, HIGH);
  Serial.println("AUTO:ROJO");
  delay(3000);
}
*/

// ============================================================================
// EJEMPLO 8: SENSOR DHT22 (Temperatura y Humedad)
// ============================================================================
// Requiere librería DHT

/*
#include "DHT.h"

#define DHTPIN 2
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();

  if (isnan(h) || isnan(t)) {
    Serial.println("ERROR:SENSOR");
    return;
  }

  Serial.print("TEMP:");
  Serial.print(t);
  Serial.print(",HUM:");
  Serial.println(h);

  delay(2000);
}
*/

// ============================================================================
// EJEMPLO 9: ENCODER ROTATIVO
// ============================================================================

/*
const int pinA = 2;
const int pinB = 3;
const int pinBoton = 4;

volatile int contador = 0;
int ultimoEstadoA;

void setup() {
  Serial.begin(9600);
  pinMode(pinA, INPUT_PULLUP);
  pinMode(pinB, INPUT_PULLUP);
  pinMode(pinBoton, INPUT_PULLUP);

  ultimoEstadoA = digitalRead(pinA);
  attachInterrupt(digitalPinToInterrupt(pinA), leerEncoder, CHANGE);
}

void leerEncoder() {
  int estadoA = digitalRead(pinA);
  int estadoB = digitalRead(pinB);

  if (estadoA != ultimoEstadoA) {
    if (estadoB != estadoA) {
      contador++;
    } else {
      contador--;
    }
    Serial.print("ENC:");
    Serial.println(contador);
  }
  ultimoEstadoA = estadoA;
}

void loop() {
  if (digitalRead(pinBoton) == LOW) {
    contador = 0;
    Serial.println("ENC:RESET");
    delay(200);
  }
}
*/

// ============================================================================
// EJEMPLO 10: COMUNICACIÓN BIDIRECCIONAL COMPLETA
// ============================================================================
// Sistema completo con protocolo de comandos

const int LED_BUILTIN_PIN = 13;
const int LED_PWM = 9;
const int SENSOR_TEMP = A0;
const int SENSOR_LUZ = A1;

String inputString = "";
bool stringComplete = false;

void setup() {
  Serial.begin(9600);
  pinMode(LED_BUILTIN_PIN, OUTPUT);
  pinMode(LED_PWM, OUTPUT);

  inputString.reserve(50);
  Serial.println("ARDUINO:READY");
}

void loop() {
  // Procesar comando si está completo
  if (stringComplete) {
    procesarComando(inputString);
    inputString = "";
    stringComplete = false;
  }
}

void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    if (inChar == '\n') {
      stringComplete = true;
    } else {
      inputString += inChar;
    }
  }
}

void procesarComando(String cmd) {
  cmd.trim();
  cmd.toUpperCase();

  if (cmd == "PING") {
    Serial.println("PONG");
  }
  else if (cmd == "LED ON") {
    digitalWrite(LED_BUILTIN_PIN, HIGH);
    Serial.println("OK:LED_ON");
  }
  else if (cmd == "LED OFF") {
    digitalWrite(LED_BUILTIN_PIN, LOW);
    Serial.println("OK:LED_OFF");
  }
  else if (cmd.startsWith("PWM ")) {
    int valor = cmd.substring(4).toInt();
    valor = constrain(valor, 0, 255);
    analogWrite(LED_PWM, valor);
    Serial.print("OK:PWM=");
    Serial.println(valor);
  }
  else if (cmd == "READ TEMP") {
    int raw = analogRead(SENSOR_TEMP);
    float voltage = raw * (5.0 / 1023.0);
    float tempC = voltage * 100.0;  // LM35: 10mV/°C
    Serial.print("TEMP:");
    Serial.println(tempC, 1);
  }
  else if (cmd == "READ LUZ") {
    int luz = analogRead(SENSOR_LUZ);
    int porcentaje = map(luz, 0, 1023, 0, 100);
    Serial.print("LUZ:");
    Serial.println(porcentaje);
  }
  else if (cmd == "READ ALL") {
    int temp = analogRead(SENSOR_TEMP);
    int luz = analogRead(SENSOR_LUZ);
    Serial.print("DATA:");
    Serial.print(temp);
    Serial.print(",");
    Serial.println(luz);
  }
  else if (cmd == "STATUS") {
    Serial.print("STATUS:LED=");
    Serial.print(digitalRead(LED_BUILTIN_PIN) ? "ON" : "OFF");
    Serial.print(",UPTIME=");
    Serial.println(millis() / 1000);
  }
  else if (cmd == "HELP") {
    Serial.println("CMDS:PING,LED ON,LED OFF,PWM n,READ TEMP,READ LUZ,READ ALL,STATUS");
  }
  else {
    Serial.print("ERROR:UNKNOWN:");
    Serial.println(cmd);
  }
}

/*
================================================================================
NOTAS DE USO:

1. Solo puede estar activo un ejemplo a la vez
2. Descomenta el ejemplo que necesites
3. Comenta todos los demás
4. El EJEMPLO 10 está activo por defecto

PINES COMUNES:
- LED integrado: Pin 13
- PWM: Pines 3, 5, 6, 9, 10, 11
- Analógicos: A0-A5
- Serial: Pines 0 (RX) y 1 (TX) - no usar para otros propósitos

BAUDRATE: 9600 (debe coincidir con el programa Python)

================================================================================
*/
