# Prácticas U4: MicroPython en ESP32

Prácticas de la unidad 4 de **Programación para Sistemas Embebidos**, escritas en MicroPython para un ESP32 DevKit.

| # | Práctica | Carpeta | Estado |
|---|---|---|---|
| 1 | Parpadeo de un LED con `while True` | [`lab1_blink`](lab1_blink/main.py) | ✅ |
| 2a | Un botón enciende y apaga el LED (toggle) | [`lab2a_toggle`](lab2a_toggle/main.py) | ✅ |
| 2b | Dos botones: uno enciende, otro apaga | [`lab2b_two_buttons`](lab2b_two_buttons/main.py) | ✅ |
| 3 | OLED muestra el estado de un botón; otro botón invierte los colores | [`lab3_oled`](lab3_oled/main.py) | ✅ |
| 4 | Interrupción que activa o desactiva el parpadeo | [`lab4_interrupt`](lab4_interrupt/main.py) | ✅ |
| 5 | Lectura de NTC y LDR por ADC mientras se presiona un botón | [`lab5_sensors`](lab5_sensors/main.py) | ✅ |
| 6a | Brillo PWM que sube mientras se mantiene un botón | [`lab6a_pwm_button`](lab6a_pwm_button/main.py) | ✅ |
| 6b | Potenciómetro (ADC) que controla el brillo PWM | [`lab6b_pwm_pot`](lab6b_pwm_pot/main.py) | ✅ |
| 7 | Clase `Gpio`: salida digital, PWM, entrada por polling y por interrupción | [`lab7_gpio_class`](lab7_gpio_class/main.py) | ✅ |
| 8 | Múltiples controles por Wi‑Fi: la PC manda comandos a la ESP32 en modo AP | [`lab8_wifi_control`](lab8_wifi_control/) | ✅ |

## Cómo probar todas las prácticas

Todos los comandos se ejecutan en una terminal de VS Code abierta en la carpeta del repositorio, con la ESP32 en `COM7`. `Ctrl+C` detiene la práctica que esté corriendo.

**0. Revisar que la placa tenga MicroPython** (si responde `micropython`, se puede seguir; si no, ver [Instalar o reinstalar MicroPython](#6-instalar-o-reinstalar-micropython)):

```powershell
py -3.12 -m mpremote connect COM7 exec "import sys; print(sys.implementation.name)"
```

La primera conexión después de grabar o reiniciar a veces falla con `could not enter raw repl`: basta con repetir el comando.

| # | Comando | Qué hacer para probarla |
|---|---|---|
| 1 | `py -3.12 -m mpremote connect COM7 run lab1_blink/main.py` | Nada: el LED de la placa parpadea cada segundo |
| 2a | `py -3.12 -m mpremote connect COM7 run lab2a_toggle/main.py` | Cada pulsación del botón 17 prende o apaga el LED de la placa |
| 2b | `py -3.12 -m mpremote connect COM7 run lab2b_two_buttons/main.py` | Botón 17 enciende, botón 18 apaga el LED de la placa |
| 3 | `py -3.12 -m mpremote connect COM7 cp -r lib : + run lab3_oled/main.py` | La OLED muestra el estado del botón 17; el botón 18 invierte los colores |
| 4 | `py -3.12 -m mpremote connect COM7 run lab4_interrupt/main.py` | Cada pulsación del botón 17 inicia o detiene el parpadeo del LED de la placa |
| 5 | `py -3.12 -m mpremote connect COM7 run lab5_sensors/main.py` | Mantener el botón 17: imprime luz (LDR) y temperatura (NTC); tapar la LDR o calentar el NTC cambia los valores |
| 6a | `py -3.12 -m mpremote connect COM7 run lab6a_pwm_button/main.py` | Mantener el botón 17 sube el rojo, el 18 sube el azul; al llegar al máximo vuelven a 0 |
| 6b | `py -3.12 -m mpremote connect COM7 run lab6b_pwm_pot/main.py` | Girar el potenciómetro cambia el brillo del rojo |
| 7 | `py -3.12 -m mpremote connect COM7 run lab7_gpio_class/main.py` | Botón 17 prende o apaga el LED de la placa; botón 18 sube el rojo 10 % por pulsación |
| 8 | Ver abajo | Usa dos terminales y la red Wi‑Fi de la ESP32 |

**Práctica 8** (detalles en [su sección](#práctica-8-múltiples-controles-por-wifi)):

```powershell
# Terminal 1: servidor en la ESP32 (se queda corriendo)
py -3.12 -m mpremote connect COM7 run lab8_wifi_control/Wifi_AP.py

# Conectar la PC a la red Wi-Fi "EASO" (contraseña 12121212)

# Terminal 2 (abrirla con el botón "+" o "dividir" del panel de terminal):
# cliente en la PC (escribir PWM1 255, ON, OFF...; exit para salir)
py -3.12 lab8_wifi_control/EspControl2.py

# Al terminar: Ctrl+C en la terminal 1 y reiniciar la placa para apagar el servidor y la red EASO
py -3.12 -m mpremote connect COM7 reset
```

Después, volver a la red Wi‑Fi normal.

---

## Hardware

**Placa:** ESP32-D0WD-V3 (DevKit), 4 MB de flash, MicroPython v1.29.0.

| Componente | GPIO | Notas |
|---|---|---|
| LED de la placa | 2 | Activo en alto |
| LED RGB rojo / verde / azul | 13 / 12 / 14 | Cátodo común, 220 Ω por color |
| Botones 1 / 2 / 3 | 17 / 18 / 19 | A GND, con el pull-up interno |
| OLED SSD1306 128x64 SDA / SCL | 22 / 21 | I2C, dirección `0x3C`, 3.3 V |
| LDR | 34 | ADC1, solo entrada |
| NTC (~2.6 kΩ a 25 °C, ver [calibración](#calibración-del-ntc)) | 32 | ADC1, con resistencia fija de 10 kΩ |
| Potenciómetro | 35 | ADC1, solo entrada |
| LED de la práctica 8 | 23 | Salida `ON`/`OFF`, con su resistencia a GND |

Los sensores analógicos usan ADC1, porque el ADC2 no se puede leer mientras el Wi‑Fi está activo.

```
LDR:   3V3 ── LDR ── GPIO34 ── 10 kΩ ── GND        (más luz   → lectura más alta)
NTC:   3V3 ── NTC ── GPIO32 ── 10 kΩ ── GND        (más calor → lectura más alta)
Pot:   3V3 ── extremo │ centro ── GPIO35 │ extremo ── GND
```

> **GPIO 12** es un pin de arranque: si está en alto al encender, el ESP32 configura la flash a 1.8 V y no arranca. No le conectes un pull-up.

---

## Preparación del entorno

1. **Python 3.12 con `mpremote`** (herramienta oficial para comunicarse con MicroPython):
   ```powershell
   py -3.12 -m pip install mpremote
   ```
2. **Firmware de MicroPython.** Descarga `ESP32_GENERIC-20260824-v1.29.0.bin` desde <https://micropython.org/download/ESP32_GENERIC/> y guárdalo en `firmware/`. Para instalarlo, consulta el [glosario](#6-instalar-o-reinstalar-micropython).
3. **Stubs para VS Code** (opcional, para que Pylance reconozca `machine`, `Pin`, etc.):
   ```powershell
   py -3.12 -m pip install --no-user --target typings micropython-esp32-stubs
   ```
   `.vscode/settings.json` ya apunta a la carpeta `typings/`.

`firmware/` y `typings/` no se suben al repositorio porque se descargan.

### Qué usa cada comando

| Herramienta | Para qué |
|---|---|
| **Python 3.12** | Corre `mpremote` y el cliente de la práctica 8 |
| **`py`** (lanzador de Python en Windows) | Elige la versión: `py -3.12` fuerza la 3.12 |
| **mpremote** (1.29.0) | Habla con la ESP32: `run`, `cp`, `reset`, `repl`, `exec` |
| **pyserial** | Abre el puerto `COM7`; lo instala `mpremote` y lo usa por dentro |
| **esptool** | Borra el flash y graba el firmware. Aquí se usa el que viene con ESP-IDF (ver [glosario](#6-instalar-o-reinstalar-micropython)) |

**¿Por qué `py -3.12` y no solo `py`?** En esta PC también está Python 3.13 (de la Microsoft Store) y es la versión por defecto, pero `mpremote` está instalado en la 3.12. Con `py` solo, el comando falla con `No module named mpremote`.

### Extensiones de VS Code

Ninguna es necesaria para **correr** las prácticas (eso lo hacen los comandos); sirven para **escribir** el código:

| Extensión | Para qué |
|---|---|
| **Python** (`ms-python.python`) | Reconoce los `.py` y permite elegir el intérprete |
| **Pylance** (`ms-python.vscode-pylance`) | Autocompletado y errores en rojo. Con los stubs de `typings/` reconoce `machine`, `network`, etc. |
| **Python Debugger** (`ms-python.debugpy`) | Depurar Python en la PC (sirve para `EspControl2.py`, no para la ESP32) |

Los stubs no son una extensión: son el paquete `micropython-esp32-stubs` en `typings/`, y solo le dicen a Pylance qué funciones tiene MicroPython. La ESP32 no los usa.

---

## Glosario de comandos

Todos se ejecutan desde la raíz del repositorio. En esta computadora `python` abre el Python de ESP-IDF, que no tiene `mpremote`. Por eso se usa `py -3.12`.

Siempre se indica **`connect COM7`**. Sin él, `mpremote` toma el primer puerto que encuentra, que puede ser otro dispositivo. El número de puerto puede cambiar: se ve en el Administrador de dispositivos como *USB-SERIAL CH340 (COMx)*.

Antes de cualquier comando, cierra los monitores seriales abiertos. Solo un programa puede usar el puerto a la vez.

### 1. Revisar que la placa tenga MicroPython

Conviene hacerlo al empezar, sobre todo si antes se cargó un programa de C o Arduino.

```powershell
py -3.12 -m mpremote connect COM7 exec "import sys; print(sys.implementation)"
```

| Resultado | Significado |
|---|---|
| `(name='micropython', version=(1, 29, 0, ''), ...)` | Lista para usar |
| `could not enter raw repl` una vez | La placa se reinició al abrir el puerto: repite el comando |
| Falla de nuevo o imprime basura | La placa tiene otro firmware (C o Arduino): [reinstala MicroPython](#6-instalar-o-reinstalar-micropython) |

### 2. Abrir la terminal de la placa (REPL)

Muestra lo que imprime el programa que esté corriendo y permite escribir Python directamente (`>>>`).

```powershell
py -3.12 -m mpremote connect COM7 repl
```

| Tecla | Qué hace |
|---|---|
| `Ctrl+C` | Detiene el programa que está corriendo |
| `Ctrl+D` | Reinicio suave: vuelve a ejecutar `boot.py` y `main.py` |
| `Ctrl+]` o `Ctrl+X` | Sale del REPL |

### 3. Ejecutar una práctica

Cada práctica tiene su comando al inicio de su sección. Todas siguen esta forma:

```powershell
py -3.12 -m mpremote connect COM7 run lab1_blink/main.py
```

`run` ejecuta el archivo desde la RAM y muestra lo que imprime. No lo guarda en la placa: al reiniciarla, desaparece. `Ctrl+C` cierra `mpremote`.

### 4. Reiniciar la placa

```powershell
py -3.12 -m mpremote connect COM7 reset
```

### 5. Archivos en la placa

En `mpremote`, el prefijo **`:`** significa "en la placa"; sin él, la ruta es de la computadora. `boot.py` viene con MicroPython y no hace nada: no hace falta borrarlo.

Listar los archivos de la placa:

```powershell
py -3.12 -m mpremote connect COM7 fs ls
```

Dejar una práctica guardada como `main.py`, que se ejecuta sola al encender la placa:

```powershell
py -3.12 -m mpremote connect COM7 cp lab1_blink/main.py :main.py
```

Borrar el `main.py` guardado:

```powershell
py -3.12 -m mpremote connect COM7 rm :main.py
```

### 6. Instalar o reinstalar MicroPython

Se usa el `esptool` de ESP-IDF. Borrar la flash elimina el programa y los datos que tenga la placa. No cambia nada permanente: después se puede volver a flashear un proyecto de C o Arduino.

```powershell
& "C:\Espressif\tools\python\v5.5.5\venv\Scripts\python.exe" -m esptool --port COM7 erase_flash
& "C:\Espressif\tools\python\v5.5.5\venv\Scripts\python.exe" -m esptool --port COM7 --baud 460800 write_flash 0x1000 firmware\ESP32_GENERIC-20260824-v1.29.0.bin
```

| Parte | Significado |
|---|---|
| `erase_flash` | Borra toda la flash (~10 s) |
| `--baud 460800` | Velocidad de escritura. Si falla a la mitad, quítalo para usar la velocidad por defecto, que es más lenta |
| `write_flash 0x1000` | Escribe el firmware a partir de la dirección `0x1000`, donde el ESP32 busca el bootloader |

---

## Práctica 1: parpadeo de un LED

```powershell
py -3.12 -m mpremote connect COM7 run lab1_blink/main.py
```

El LED de la placa (GPIO 2) se enciende 1 s y se apaga 1 s, sin fin.

### Código, bloque por bloque

**Imports**

| Línea | Qué es |
|---|---|
| `from machine import Pin` | `machine` es el módulo de MicroPython que controla el hardware (`Pin`, `PWM`, `ADC`, `I2C`...). No existe en el Python de PC |
| `import time` | Versión de MicroPython de `time`, con funciones propias como `sleep_ms()` y `ticks_ms()` |

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `LED_PIN` | `2` | El LED azul de la DevKit está en el GPIO 2, con su resistencia. Es activo en alto: `1` lo enciende |
| `ON_TIME_MS` | `1000` | Tiempo encendido. Separado de `OFF_TIME_MS` para cambiar la proporción encendido/apagado sin tocar el ciclo |
| `OFF_TIME_MS` | `1000` | Tiempo apagado |

**`Pin(LED_PIN, Pin.OUT, value=0)`**: la firma completa es `Pin(id, mode=-1, pull=-1, *, value=None, drive=None, alt=None)`.

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `id` | `2` | Número de GPIO | — |
| `mode` | `Pin.OUT` (`3`) | Salida *push-pull*: entrega 3.3 V con `1` y 0 V con `0` | `Pin.IN` (`1`): entrada. `Pin.OPEN_DRAIN` (`7`): solo baja a 0 V y con `1` queda flotando, así que el LED no encendería |
| `pull` | sin indicar | Las resistencias pull-up/pull-down solo tienen sentido en entradas | `Pin.PULL_UP`, `Pin.PULL_DOWN` |
| `value` | `0` | Nivel inicial, aplicado **antes** de activar la salida | Sin él, el LED podría encender un instante al arrancar |
| `drive` | sin indicar | Corriente máxima del pin; por defecto `Pin.DRIVE_2` | `Pin.DRIVE_0` a `Pin.DRIVE_3` |

**Ciclo principal**

| Elemento | Explicación |
|---|---|
| `while True:` | *Superloop*: lo de antes se ejecuta una vez (como `setup()` en Arduino) y el bloque se repite siempre (como `loop()`) |
| `led.on()` / `led.off()` | Equivalen a `led.value(1)` / `led.value(0)` |
| `time.sleep_ms(1000)` | Espera **al menos** 1000 ms y, mientras tanto, ejecuta los *callbacks* pendientes. Se prefirió a `time.sleep(1)`, que usa segundos con decimales, para trabajar todo en milisegundos enteros |

**¿Se bloquea el CPU?** No. En el ESP32, MicroPython corre como una tarea de FreeRTOS y cede el CPU mientras duerme. Por eso este ciclo no dispara el *watchdog*, a diferencia de un ciclo sin retardos.

### Resultados

| | Esperado | Medido en la placa (8 ciclos) |
|---|---|---|
| Periodo | 2000 ms (0.5 Hz) | **2000.15 ms** (2000.53 ms el primer ciclo) |
| Encendido / apagado | 1000 / 1000 ms | 50 % |
| Error acumulado en 16 s | Unos µs por ciclo | **+1.6 ms** |

`sleep_ms` cuenta desde que se llama, así que el tiempo de `on()`, `off()` y del propio ciclo se suma en cada periodo y el error se acumula (~0.27 s por hora). En la medición, un `print()` por ciclo inflaba un poco ese exceso. Para un LED no importa; para acciones periódicas precisas, el siguiente tiempo se calcula desde el ideal (`siguiente = siguiente + intervalo`).

---

## Práctica 2a: botón toggle

```powershell
py -3.12 -m mpremote connect COM7 run lab2a_toggle/main.py
```

Cada vez que se presiona el botón del GPIO 17, el LED de la placa (GPIO 2) cambia de estado: si estaba apagado se enciende, y al revés. Mantener el botón presionado no lo vuelve a cambiar.

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `LED_PIN` | `2` | LED de la placa, igual que en la práctica 1 |
| `BUTTON_PIN` | `17` | Botón conectado entre el GPIO 17 y GND |
| `PRESSED` | `0` | Con pull-up, el botón presionado conecta el pin a GND y lee 0 |
| `RELEASED` | `1` | Suelto, la pull-up lleva el pin a 3.3 V y lee 1 |
| `POLL_MS` | `30` | Periodo de lectura del botón; mayor que la duración de los rebotes (ver abajo) |

`PRESSED` y `RELEASED` dejan claro en el código que la lógica está invertida: presionado es 0.

**`Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)`**

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `mode` | `Pin.IN` (`1`) | Entrada: el pin solo lee el voltaje | — |
| `pull` | `Pin.PULL_UP` (`2`) | Resistencia interna (~45 kΩ) del pin a 3.3 V | `Pin.PULL_DOWN` con el botón a 3V3 (lógica directa, otro cableado). Sin pull: al soltar el botón el pin queda flotando y lee 0 o 1 al azar |

**Detección de flanco**

La condición `current == PRESSED and previous == RELEASED` solo es verdadera en la lectura en que el botón pasa de suelto a presionado (flanco de bajada):

| Lectura | `previous` | `current` | ¿Cambia el LED? |
|---|---|---|---|
| Suelto | 1 | 1 | No |
| **Recién presionado** | **1** | **0** | **Sí** |
| Sigue presionado | 0 | 0 | No |
| Recién soltado | 0 | 1 | No |

Con una bandera y una espera fija de 200 ms después de cada presión, mantener el botón cambiaría el LED cada 200 ms; con el flanco, cambia una sola vez.

`previous` empieza en `RELEASED`: si el programa arranca con el botón ya presionado, se cuenta como una presión.

**Antirrebote por periodo de lectura**

Al presionar o soltar, el contacto puede rebotar: el pin cambia varias veces entre 0 y 1 durante unos milisegundos (típicamente menos de 10 ms). Si el botón se lee cada 30 ms, cada presión se detecta una sola vez sin código extra. Ejemplo con un rebote entre 100 y 105 ms:

| Tiempo | Lectura | Motivo |
|---|---|---|
| 90 ms | 1 | Suelto |
| 120 ms | 0 | Los rebotes ya terminaron |
| 150 ms | 0 | Sigue presionado: no hay flanco nuevo |

Si una lectura cae justo durante el rebote, puede dar 0 o 1, pero la siguiente ya es estable: la secuencia queda `1, 0, 0` o `1, 1, 0`, y en ambos casos hay un solo flanco. Al soltar queda `0, 1, 1` o `0, 0, 1`: ningún flanco de bajada.

El costo es que el LED puede tardar hasta 30 ms en responder, lo cual no se percibe. Una persona no presiona más de ~10 veces por segundo (una cada 100 ms), así que no se pierden presiones.

**`led.toggle()`**

Invierte el nivel de la salida. Está disponible en el port de ESP32. Alternativas: `led.value(1 - led.value())`, o una variable propia con el estado del LED, que habría que mantener sincronizada con el pin.

### Resultados

Se probó la misma lógica con contadores agregados y, en paralelo, una lectura rápida del pin cada 0.2 ms para contar los cambios reales.

| | Esperado | Medido |
|---|---|---|
| Cambios del LED por presión | 1 | **28 cambios en 28 presiones** |
| Presiones rápidas | Ninguna perdida | Ninguna perdida, a una presión cada 240 a 270 ms |
| Mantener presionado | Un solo cambio | Sin cambios durante una pausa de 2.6 s. Probable presión sostenida, no confirmada |
| Rebotes | Varios cambios del pin por presión | **Ninguno detectado**: exactamente 2 cambios por presión (al presionar y al soltar) |

La predicción de los rebotes no se cumplió: este botón no rebotó de forma visible con lecturas cada 0.2 ms. El antirrebote se mantiene porque no cuesta nada y protege con botones que sí rebotan o que se desgastan con el uso.

---

## Práctica 2b: botón de encendido y botón de apagado

```powershell
py -3.12 -m mpremote connect COM7 run lab2b_two_buttons/main.py
```

El botón del GPIO 17 enciende el LED de la placa y el del GPIO 18 lo apaga. Al soltar un botón, el LED conserva su estado. Si se presionan los dos, gana el apagado.

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `LED_PIN` | `2` | LED de la placa |
| `ON_BUTTON_PIN` | `17` | Botón de encendido, a GND |
| `OFF_BUTTON_PIN` | `18` | Botón de apagado, a GND |
| `PRESSED` / `RELEASED` | `0` / `1` | Lógica invertida por la pull-up, igual que en la práctica 2a |
| `POLL_MS` | `30` | Periodo de lectura. Aquí no se necesita para el antirrebote (ver abajo); solo evita leer los botones miles de veces por segundo |

Los dos botones se configuran igual que en la 2a: `Pin.IN` con `Pin.PULL_UP`.

**Nivel en lugar de flanco**

En la 2a, cada presión *cambiaba* el LED, por lo que había que detectar el flanco para no repetir el cambio mientras el botón seguía presionado. Aquí cada botón *fija* un estado: `led.on()` con el LED ya encendido no cambia nada, y lo mismo `led.off()` con el LED apagado. Estas operaciones son **idempotentes**: aplicarlas una vez o muchas da el mismo resultado.

Por eso basta con leer el nivel de cada botón, sin guardar la lectura anterior. Mantener el botón 17 llama a `on()` cada 30 ms y el LED sigue encendido. Por la misma razón, los rebotes no afectan: si el pin rebota, `on()` se llama una o varias veces con el mismo resultado.

**Los dos botones a la vez: gana el apagado**

| Botón 17 (ON) | Botón 18 (OFF) | Resultado |
|---|---|---|
| Suelto | Suelto | El LED conserva su estado |
| Presionado | Suelto | Enciende |
| Suelto | Presionado | Apaga |
| Presionado | Presionado | **Apaga** |

Se eligió que gane el apagado por la convención de seguridad en control: el paro tiene prioridad sobre el arranque. Es el comportamiento de un **latch SR con prioridad al reset** (S = botón 17, R = botón 18, Q = LED), el mismo del circuito de arranque y paro con enclavamiento de un motor.

La condición `on_level == PRESSED and off_level == RELEASED` evita un *glitch*. Sin la segunda parte, con los dos botones presionados el ciclo ejecutaría `on()` y, microsegundos después, `off()`: el LED recibiría un pulso de encendido muy corto cada 30 ms.

**Una sola lectura por ciclo**

`on_level` y `off_level` guardan la lectura de cada botón al inicio del ciclo, así los dos `if` deciden con los mismos valores. Si se llamara a `off_button.value()` en cada `if`, el botón podría cambiar entre las dos lecturas y cada `if` vería un estado distinto.

### Resultados

| Caso | Esperado | Resultado |
|---|---|---|
| Presionar 17 | Enciende y se queda encendido al soltar | ✅ Medido |
| Presionar 18 | Apaga y se queda apagado al soltar | ✅ Medido |
| 18 con el LED ya apagado | Sigue apagado | ✅ Medido |
| Alternar 17 y 18 rápido | Ningún cambio perdido | ✅ Medido: 14 cambios, uno cada ~300 ms |
| 17 con el LED ya encendido | Sigue encendido | ✅ Verificado a mano |
| Mantener 18 y presionar 17 | Sigue apagado | ✅ Verificado a mano |
| Mantener 17 y presionar 18 | Se apaga mientras 18 está presionado y vuelve a encender al soltarlo | ✅ Verificado a mano |

"Medido": registrado en la placa con una copia del programa que imprime cada cambio de los botones y del LED. "Verificado a mano": observado con el programa real.

---

## Práctica 3: estado de un botón en la pantalla OLED

Esta práctica usa el driver `lib/ssd1306.py`, que tiene que estar en la placa: `run` solo envía `main.py`, no los archivos que importa. El comando copia primero la carpeta `lib/` (`cp -r lib :`) y después ejecuta la práctica; el `+` encadena los dos en una sola conexión.

```powershell
py -3.12 -m mpremote connect COM7 cp -r lib : + run lab3_oled/main.py
```

La pantalla muestra `Button 17:` y debajo `PRESSED` o `RELEASED` según el botón del GPIO 17. Cada presión del botón del GPIO 18 invierte los colores (fondo blanco y letras negras, y al revés).

### Código, bloque por bloque

**El bus I2C:** `I2C(I2C_ID, sda=Pin(22), scl=Pin(21), freq=400000)`. La firma es `I2C(id, *, scl, sda, freq=400_000, timeout=50_000)`.

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `id` | `0` | Periférico I2C por hardware número 0. El ESP32 tiene dos: `0` y `1` | `1` funciona igual. `SoftI2C` genera el protocolo por software: más lento y ocupa el CPU |
| `sda` / `scl` | `Pin(22)` / `Pin(21)` | Datos y reloj. El ESP32 puede llevar el I2C a casi cualquier pin con la *GPIO matrix* | — |
| `freq` | `400000` | Reloj a 400 kHz (*Fast Mode*), el máximo del SSD1306. Es el valor por defecto, escrito para que se vea | `100000` (*Standard Mode*): dibujar tardaría ~4 veces más |
| `timeout` | sin indicar (50 000 µs) | Espera máxima si el esclavo retiene el reloj (*clock stretching*) | — |

**La pantalla:** `ssd1306.SSD1306_I2C(128, 64, i2c)` es el driver oficial de *micropython-lib*. Reserva un **framebuffer** en la RAM del ESP32 (128 × 64 / 8 = **1024 bytes**, un bit por píxel), y envía a la pantalla unos 25 comandos de configuración. La dirección I2C por defecto es `0x3C`.

Dibujar tiene dos pasos:

| Paso | Qué hace | ¿Usa el bus I2C? |
|---|---|---|
| `fill()`, `text()` | Modifican el framebuffer en la RAM del ESP32 | No |
| `show()` | Envía los 1024 bytes a la memoria de la pantalla | Sí: es lo que tarda |

Hasta que se llama a `show()`, la pantalla no cambia. `text(s, x, y, c=1)` usa la fuente integrada de 8 × 8 píxeles: caben 16 caracteres por línea y 8 líneas, y `x, y` es la esquina superior izquierda. El estado va en `y = 16`, con una línea vacía bajo el título.

**`STATE_TEXT`:** un diccionario que asocia cada nivel con su texto (`STATE_TEXT[0]` es `"PRESSED"`). Es una tabla de búsqueda, en lugar de un `if/else`.

**Redibujar solo cuando cambia:** `shown_level` guarda el estado que está en la pantalla, y `show_state()` solo se llama cuando el botón cambia. Redibujar cada 100 ms sin cambios ocuparía el bus I2C el 27 % del tiempo y alargaría cada vuelta del ciclo ~27 ms. `show_state()` es una función porque se dibuja en dos lugares: al arrancar, para que la pantalla no quede vacía, y en cada cambio.

**Invertir los colores:** `oled.invert(1)` envía un solo comando al SSD1306 (`0xA7`; `0xA6` para volver a normal), y el chip invierte la imagen por hardware. El framebuffer no cambia, así que no se redibuja nada. El botón 18 usa la misma detección de flanco de la práctica 2a, y `inverted` alterna entre 0 y 1.

**Ruido al encender:** el SSD1306 guarda datos al azar en su memoria al recibir alimentación. El driver enciende la pantalla y enseguida envía una imagen vacía, así que el ruido, si aparece, dura menos de un `show()` (~27 ms). En las pruebas no se vio.

### Resultados

Medido en la placa con una copia del programa que toma el tiempo de cada operación (61 redibujos y 37 inversiones):

| Medición | Esperado | Medido |
|---|---|---|
| Dirección de la pantalla | `0x3C` | `0x3C` |
| `show()` | 1024 bytes × 9 bits / 400 kHz = 23 ms, más comandos y sobrecarga: 24 a 27 ms | **26.8 ms** (26.785 a 26.945) |
| `fill()` + 2 × `text()` | Mucho menos que `show()` | **0.68 ms** |
| `invert()` | Un comando: < 0.5 ms | **0.43 ms** |
| Inicialización de la pantalla | — | **35.4 ms** |
| Redibujos | Uno por cambio del botón 17 | Uno por cambio, sin repeticiones |
| Inversiones | Una por presión del botón 18 | Una por presión |
| Ruido al encender | Posible, < 27 ms | No se vio |

`show()` es el 97 % del tiempo de dibujar: lo que cuesta es enviar la imagen, no dibujarla en la RAM.

---

## Práctica 4: interrupción que activa o detiene el parpadeo

```powershell
py -3.12 -m mpremote connect COM7 run lab4_interrupt/main.py
```

Cada presión del botón del GPIO 17 genera una interrupción que activa o detiene el parpadeo del LED de la placa (500 ms encendido, 500 ms apagado). El ciclo principal solo se encarga del LED.

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `RELEASED` | `1` | Nivel del botón suelto (pull-up) |
| `DEBOUNCE_MS` | `200` | Cambios del botón más cercanos que esto al último aceptado se consideran rebotes. Permite hasta 5 presiones por segundo |
| `BLINK_HALF_PERIOD_MS` | `500` | Tiempo entre cambios del LED: periodo de 1 s |
| `POLL_MS` | `10` | Cada cuánto despierta el ciclo principal; es el retraso máximo de reacción |

**Registrar la interrupción:** `button.irq(handler=on_button_change, trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING)`. La firma es `irq(handler=None, trigger=IRQ_FALLING|IRQ_RISING, *, priority=1, wake=None, hard=False)`.

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `handler` | `on_button_change` | Función que se llama en cada interrupción; recibe el `Pin` que la generó | — |
| `trigger` | `IRQ_FALLING \| IRQ_RISING` | Los dos flancos: al presionar (1 → 0) y al soltar (0 → 1). El `\|` combina los dos bits, como una máscara en C | Solo `IRQ_FALLING` (ver por qué no, más abajo). `IRQ_LOW_LEVEL` se dispara continuamente mientras el botón está presionado |
| `hard` | sin indicar (`False`) | Interrupción suave | `hard=True` no está disponible para pines en este port: da `extra keyword arguments given` |

**Interrupción suave contra dura**

| | Suave (la que se usa) | Dura (`hard=True`, otros ports) |
|---|---|---|
| Qué hace la interrupción real | La ISR del driver, escrita en C, solo agenda la función de Python | La función de Python corre dentro de la ISR |
| Cuándo corre la función | En la tarea principal, entre dos instrucciones de Python o durante `sleep_ms()` | De inmediato |
| ¿Puede reservar memoria? | Sí | No: crear listas o números de punto flotante da `MemoryError` |
| Retraso | Decenas a cientos de µs | Pocos µs |

Es el mismo patrón que en FreeRTOS: una ISR mínima que avisa y una tarea que hace el trabajo. Aquí MicroPython lo hace internamente.

**La función de la interrupción**

| Línea | Explicación |
|---|---|
| `global blinking, last_change_ms` | En Python, asignar una variable dentro de una función crea una variable local nueva. `global` hace que la asignación cambie la variable del programa. Para solo leerla no hace falta |
| `time.ticks_diff(now, last_change_ms) < DEBOUNCE_MS` | Antirrebote: si el cambio llega a menos de 200 ms del último aceptado, se ignora. `ticks_diff()` y no una resta, porque `ticks_ms()` vuelve a 0 cada 2³⁰ ms (~12.4 días) y `ticks_diff()` da el resultado correcto aunque el contador haya dado la vuelta |
| `last_change_ms = now` | Cualquier cambio aceptado, también al soltar, reinicia la ventana del antirrebote |
| `if pin.value() == RELEASED: return` | Si el cambio aceptado fue soltar, solo reinicia la ventana y no cambia el parpadeo |
| `blinking = (blinking == False)` | Invierte el booleano: si era `False`, la comparación da `True`, y al revés. Equivale a `not blinking` sin el operador `not` |

La función no toca el LED: solo cambia la bandera. El LED se maneja en un único lugar, el ciclo principal, así que dos partes del programa nunca escriben el pin al mismo tiempo.

**Por qué se escucha al soltar y por qué la ventana se reinicia también al soltar**

Con interrupciones aparecen rebotes que el *polling* de la práctica 2a no veía: el hardware detecta flancos de nanosegundos, mientras que una lectura cada 0.2 ms pierde los rebotes más rápidos. Al **soltar**, el contacto también rebota (`0 → 1 → 0 → 1`), y ese `1 → 0` intermedio es un flanco de bajada: para una interrupción que solo escucha `IRQ_FALLING`, soltar el botón parece otra presión.

El código llegó a esta forma en tres versiones, cada una medida en la placa:

| Versión | Qué hacía | Problema |
|---|---|---|
| 1. Solo `IRQ_FALLING` + antirrebote de 200 ms desde la última presión | La ventana solo se abría al presionar | Si el botón se mantenía más de 200 ms, la ventana ya había vencido al soltar, y los rebotes del soltar se aceptaban como presiones: el LED se activaba o detenía solo |
| 2. La anterior + `if pin.value() == RELEASED: return` al inicio | Como la interrupción es suave, la función corre un poco después del flanco; si para entonces el pin ya lee 1, era un rebote del soltar y se descarta | Reduce el problema (rechazó 11 interrupciones en la prueba), pero no lo elimina: si la función corre a mitad del rebote, el pin todavía puede leer 0. Aparecieron presiones aceptadas a solo 201 ms entre sí |
| 3. **Los dos flancos, y cualquier cambio aceptado reinicia la ventana** (versión final) | Al soltar, el flanco de subida abre una ventana nueva de 200 ms; los rebotes del soltar llegan en los milisegundos siguientes y caen dentro de esa ventana | — |

La comprobación del nivel (`pin.value() == RELEASED`) se mantiene en la versión final, pero cambió de función: ya no es un filtro contra rebotes, sino lo que distingue un soltar de una presión una vez que el cambio pasó el antirrebote.

**El ciclo principal no se bloquea 500 ms**

Con `led.toggle()` seguido de `sleep_ms(500)`, una presión para detener podía esperar hasta 500 ms a que terminara la espera. Aquí el ciclo despierta cada 10 ms y compara la hora con `next_toggle_ms`:

| Situación | Qué hace |
|---|---|
| `blinking == False` | Apaga el LED y hace `next_toggle_ms = now`, para que al reactivar el parpadeo el LED encienda de inmediato |
| Ya llegó la hora del siguiente cambio | Cambia el LED y agenda el siguiente |
| Todavía no es la hora | Duerme 10 ms |

`next_toggle_ms = ticks_add(next_toggle_ms, 500)` calcula el siguiente cambio desde el tiempo ideal, no desde el real (`now + 500`): el retraso de hasta 10 ms de cada cambio no se acumula.

### Resultados

Medido en la placa con copias del programa que registran cada interrupción y el tiempo de reacción.

| Medición | Esperado | Medido |
|---|---|---|
| `hard=True` | Disponible (predicción) | **No disponible** en este port: la predicción falló |
| Reacción al activar o detener | ≤ 10 ms | **0.5 a 10.3 ms** |
| Medio periodo | 500 ms, cada cambio de 0 a 10 ms tarde, sin acumularse | **492 a 506 ms**, promedio 498.4 ms |
| Rebotes vistos por la interrupción | Pocos | **33 de 72 interrupciones** rechazadas por el antirrebote (versión final) |
| Presiones falsas al soltar | Ninguna (versión final) | **0** presiones aceptadas que duraran menos de 40 ms; ningún cambio al soltar en la prueba manual |

El promedio queda por debajo de 500 ms porque el primer cambio de cada activación llega hasta 10 ms tarde (el ciclo estaba dormido cuando entró la interrupción), y los siguientes se agendan desde el tiempo ideal: el primer intervalo de cada racha mide ~492 ms.

En la versión final hubo 23 presiones aceptadas pero solo 16 soltares: en los toques de menos de 200 ms, el flanco de soltar cae dentro de la ventana de la presión y se descarta. No afecta, porque soltar no cambia nada.

---

## Práctica 5: lectura de LDR y NTC por ADC

```powershell
py -3.12 -m mpremote connect COM7 run lab5_sensors/main.py
```

Mientras se mantiene presionado el botón del GPIO 17, el programa lee la LDR (luz) y el NTC (temperatura) cada 500 ms, imprime los valores en la terminal y enciende el LED de la placa como indicador.

```
LDR: 2738 mV | NTC: 17.8 C
```

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `READ_PERIOD_MS` | `500` | Dos lecturas por segundo: legibles en la terminal |
| `LDR_PIN` / `NTC_PIN` | `34` / `32` | ADC1 canal 6 y canal 4. ADC1 porque el ADC2 no se puede leer con el Wi‑Fi activo |
| `UV_PER_MV` / `UV_PER_V` | `1000` / `1000000` | Conversión de microvoltios a mV y a V |
| `SUPPLY_V` | `3.3` | Voltaje del divisor del NTC |
| `FIXED_RESISTOR_OHM` | `10000` | Resistencia fija del divisor del NTC |
| `NTC_R0_OHM` / `NTC_T0_K` | `3540` / `291.65` | Punto de calibración: resistencia medida del NTC a 18.5 °C (ver *Calibración*) |
| `NTC_BETA` | `3950` | Constante B del NTC; valor típico, no medido |
| `KELVIN_OFFSET` | `273.15` | Conversión de kelvin a °C |
| `NTC_MIN_V` / `NTC_MAX_V` | `0.2` / `3.2` | Fuera de este rango la lectura no es válida (ver *Fuera de rango*) |

**El ADC:** `ADC(Pin(34), atten=ADC.ATTN_11DB)`. La firma es `ADC(id, *, sample_ns, atten)`.

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `id` | `Pin(34)` / `Pin(32)` | El pin define el canal del ADC | — |
| `atten` | `ADC.ATTN_11DB` (`3`) | Atenuador de entrada. Sin atenuar, el ADC mide hasta ~1.1 V; con 11 dB el rango llega a ~3.1 V | `ATTN_0DB` (~0.95 V), `ATTN_2_5DB` (~1.25 V), `ATTN_6DB` (~1.75 V): más finos, pero los divisores llegan a 3.3 V y se saturarían |

**Formas de leer**

| Método | Devuelve | Uso |
|---|---|---|
| `read()` | 0 a 4095, crudo | Obsoleto en MicroPython (`deprecated`); igual que `atten()` |
| `read_u16()` | 0 a 65535, crudo escalado | Portátil entre placas, pero no está en voltios |
| **`read_uv()`** | **Microvoltios calibrados** | **El que se usa.** El ADC del ESP32 no es lineal y varía entre chips; este método corrige la lectura con la calibración de fábrica grabada en los eFuses del chip (*"VRef calibration in efuse"*, según `esptool`) |

La fórmula del NTC necesita voltios reales: un error de 50 mV equivale a ~1.4 °C.

**`read_temperature_c()`: de voltaje a temperatura**

El NTC está del lado de 3V3 del divisor (3V3 → NTC → GPIO32 → 10 kΩ → GND), igual que la LDR: más temperatura, menos resistencia, más voltaje.

| Paso | Fórmula | Ejemplo (lectura en reposo) |
|---|---|---|
| 1. Voltaje | `read_uv() / 1 000 000` | 2.419 V |
| 2. Resistencia del NTC | `R_fija × (3.3 − V) / V` | 10 000 × 0.881 / 2.419 = 3 642 Ω |
| 3. Ecuación Beta | `1/T = 1/T0 + ln(R/R0) / B` | 1/291.65 + ln(3642/3540) / 3950 = 0.0034360 |
| 4. Kelvin a °C | `1/(1/T) − 273.15` | 291.03 − 273.15 = **17.9 °C** |

`math.log` es el logaritmo natural (ln).

La fórmula del paso 2 depende de la posición del NTC. Con el NTC del lado de GND sería `R_fija × V / (3.3 − V)`: usar la fórmula de una conexión con la otra da temperaturas sin sentido.

**Fuera de rango:** si el voltaje está fuera de 0.2 a 3.2 V, la función devuelve `None` (el "sin valor" de Python, como `NULL` en C) y el programa muestra `out of range`.

- Con el NTC desconectado, la resistencia fija lleva el pin a 0 V. Pero `read_uv()` no devuelve 0: con una lectura cruda de 0, la calibración da **~142 mV** (medido). Un límite de 0.1 V dejaría pasar esa lectura y mostraría una temperatura falsa (~−20 °C); por eso el mínimo es 0.2 V, que con este NTC corresponde a una temperatura muy por debajo de la de cualquier cuarto.
- Con el NTC en corto, el pin lee ~3.3 V. Además, con V = 0 la fórmula dividiría entre cero.

**El ciclo:** con el botón suelto, apaga el LED y revisa cada 30 ms. Con el botón presionado, enciende el LED, lee, imprime y espera 500 ms; por eso, al soltar, el LED puede tardar hasta 500 ms en apagarse. `"{:.1f} C".format(t)` da un decimal, como `printf("%.1f")`. `None` se compara con `is not`, no con `!=`.

### Calibración del NTC

El NTC usado no es de 10 kΩ: a 18.5 °C mide **3 540 Ω** (con 10 kΩ nominales mediría ~13.4 kΩ a esa temperatura). Su valor no viene impreso.

La ecuación Beta funciona con **cualquier par conocido de resistencia y temperatura**, no solo con 25 °C. Por eso la referencia es el punto medido: `R0 = 3540 Ω` a `T0 = 18.5 °C` (temperatura del cuarto según un termómetro). Esto evita suponer un valor nominal y absorbe otros errores pequeños, como que la fuente no sea exactamente 3.3 V. El valor equivalente a 25 °C sería 3540 / e^(3950 × (1/291.65 − 1/298.15)) ≈ **2.6 kΩ**.

Un solo punto no permite medir B: se usa 3950, el valor más común. Cerca de 18.5 °C el error es mínimo y crece al alejarse; por ejemplo, si el B real fuera 3435, a 32 °C el programa marcaría ~1.5 °C de más. Para calibrar B haría falta un segundo punto conocido (por ejemplo, agua con hielo a 0 °C).

### Problemas encontrados al armar

| Síntoma | Causa | Solución |
|---|---|---|
| LDR y NTC en 142 mV fijos y el botón sin respuesta | Alimentación del protoboard desconectada | Reconectar 3V3 y GND |
| NTC en ~2.42 V constante, sin reaccionar al calor, y caídas a 0 al tocarlo | Las patas del NTC de perla son muy delgadas y el protoboard no las sujetaba; además, el pin compartía camino con el divisor de la LDR | Reacomodar el NTC en filas propias, con las patas firmes, y calentarlo sin tocar las patas |
| Una lectura aislada de 18.5 kΩ | Contacto parcial: agrega resistencia en serie | Contacto firme; solo cuentan las lecturas estables |

Para calentar el NTC sin moverlo ni mojarlo, se tocó la gota con un llavero de metal tibio.

### Resultados

**Ruido** (64 lecturas seguidas, sin tocar nada):

| Sensor | Mínimo | Máximo | Variación | Tiempo de `read_uv()` |
|---|---|---|---|---|
| LDR | 2 723 mV | 2 740 mV | 17 mV | 91 µs |
| NTC | 2 402 mV | 2 427 mV | 25 mV (≈ ±0.4 °C) | 86 µs |

**Con el botón presionado** (47 lecturas, una cada ~502 ms):

| Situación | LDR | NTC |
|---|---|---|
| Reposo | ~2 700 mV | 17.8 a 18.0 °C |
| LDR tapada con el dedo | 1 150 a 1 260 mV | Sin cambio |
| NTC con el llavero tibio | Sin cambio | Sube gradualmente hasta 25.4 °C |
| Al retirar el llavero | Sin cambio | Baja gradualmente |

Los sensores no se afectan entre sí: tapar la LDR no movió el NTC y calentar el NTC no movió la LDR.

| Predicción | Resultado |
|---|---|
| Ruido de ±10 a 20 mV | Variación total de 17 y 25 mV |
| LDR con luz: ~2 500 mV | ~2 700 mV |
| LDR tapada: ~700 mV | ~1 200 mV: con esta luz el dedo deja pasar más |
| NTC en reposo: 18.5 °C (punto de calibración) | 17.9 °C: 0.6 °C menos, dentro del ruido y de la variación de la temperatura del cuarto |
| El NTC sube al calentarlo | Sube hasta 25.4 °C y regresa |

### Observación: mantener presionado contra toggle

El enunciado pide que las lecturas se hagan **mientras el botón está presionado**, y así se implementó: el programa lee el **nivel** del botón. Para lecturas largas (por ejemplo, mientras se calienta el NTC) resulta incómodo sostenerlo.

Una alternativa más cómoda sería un **toggle**: una presión empieza las lecturas y otra las detiene. Se implementaría con la misma detección de flanco de la práctica 2a (`current == PRESSED and previous == RELEASED`) para alternar una bandera `reading`, y el ciclo leería mientras la bandera esté activa. No se eligió porque se aparta del enunciado; queda como recomendación.
## Práctica 6a: brillo PWM que sube mientras se mantiene un botón

```powershell
py -3.12 -m mpremote connect COM7 run lab6a_pwm_button/main.py
```

Mientras se mantiene presionado el botón del GPIO 17, el brillo del rojo del LED RGB sube poco a poco; al llegar al máximo vuelve a 0 y empieza de nuevo. El botón del GPIO 18 hace lo mismo con el azul. Cada color es independiente: si se mantienen los dos, el LED se ve magenta. La terminal muestra el porcentaje de cada color cuando cambia.

```
Red: 41% | Blue: 0%
```

### Qué es PWM

El GPIO solo puede estar en 0 V o en 3.3 V. Para que el LED parezca encender a medias, el pin se prende y se apaga muy rápido, y el ojo promedia la luz. Dos números definen la señal:

| Término | Significado | Valor usado |
|---|---|---|
| Frecuencia | Cuántos ciclos de encendido/apagado hay por segundo | 5000 Hz (periodo de 200 µs) |
| Ciclo de trabajo (*duty cycle*) | Qué fracción de cada periodo el pin está en alto | 0 % (apagado) a 100 % (siempre encendido) |

```
duty 25 %   ‾|___|‾|___|‾|___      el LED se ve tenue
duty 75 %   ‾‾‾|_|‾‾‾|_|‾‾‾|_      el LED se ve brillante
```

En el ESP32 esto lo genera el periférico **LEDC** por hardware: una vez configurado, el pin sigue oscilando aunque el programa esté en `sleep`. El código solo cambia el ciclo de trabajo.

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `RED_PIN` / `BLUE_PIN` | `13` / `14` | Rojo y azul del LED RGB. El verde (GPIO 12) es pin de arranque (*strapping*): si está en alto al encender, la ESP32 no arranca. Con el LED a GND no pasa, pero así no hay nada que aclarar |
| `RED_BUTTON_PIN` / `BLUE_BUTTON_PIN` | `17` / `18` | Un botón por color |
| `PWM_FREQ_HZ` | `5000` | Muy por encima de lo que el ojo ve parpadear (~100 Hz). La misma que usó el compañero |
| `DUTY_U16_MAX` | `65535` | Valor de `duty_u16()` que equivale a 100 % |
| `LEVELS` | `1024` | Pasos de la rampa (0 a 1023), igual que el `duty()` de 10 bits del compañero |
| `STEP_MS` | `5` | 1024 pasos × ~5.75 ms ≈ 6 s para la rampa completa |
| `PERCENT` | `100` | Escala del porcentaje que se imprime |

**La salida PWM:** `PWM(Pin(13), freq=5000, duty_u16=0)`

| Argumento | Valor usado | Significado | Alternativas |
|---|---|---|---|
| `dest` | `Pin(13)` | Pin por el que sale la señal | — |
| `freq` | `5000` | Frecuencia en Hz | Más alta reduce la resolución real del LEDC; más baja (<100 Hz) se ve parpadear |
| `duty_u16` | `0` | Ciclo de trabajo inicial, 0 a 65535. En 0 el LED arranca apagado | `duty_ns` (tiempo en alto en nanosegundos) |

**`duty_u16()` contra `duty()`**

| Método | Rango | Comentario |
|---|---|---|
| `duty(d)` | 0 a 1023 | Lo usa el compañero. Solo existe en el puerto ESP32/ESP8266; ya no aparece en la documentación general |
| `duty_u16(d)` | 0 a 65535 | El estándar de MicroPython en todos los puertos. Si la resolución real del hardware es menor, el driver la ajusta solo |

Para conservar la rampa de 1024 pasos del compañero, el nivel se lleva de 0 a 1023 y se escala:

```python
red.duty_u16(red_level * DUTY_U16_MAX // (LEVELS - 1))
```

Se divide entre `LEVELS - 1` (1023) y no entre 1024 para que el nivel 1023 dé exactamente 65535 (100 %). Primero se multiplica y luego se divide (`//`, división entera) para no perder precisión.

**La rampa con `%`**

```python
if red_button.value() == PRESSED:
    red_level = (red_level + 1) % LEVELS
```

Cada vuelta del ciclo con el botón presionado sube un paso. `%` (módulo) devuelve el residuo de la división: `1023 + 1 = 1024`, y `1024 % 1024 = 0`, así que el nivel regresa a 0 sin otro `if`. El compañero lo hace con un `if duty_c == 1024: duty_c = 0` dentro del `if` del botón; aquí se evita el `if` anidado.

Si se graficara el brillo mientras se mantiene el botón, la forma es un **diente de sierra**:

```
100 %       /|      /|      /
           / |     / |     /
          /  |    /  |    /
  0 %   _/   |___/   |___/
        ~6 s
```

**Imprimir solo cuando cambia:** el compañero imprime en cada vuelta (cada 5 ms, unas 400 líneas por segundo con dos LEDs) y la terminal se vuelve ilegible. Aquí se arma el texto, se compara con el último impreso y solo se imprime si es distinto. Como el porcentaje sube 1 cada ~10 pasos, salen ~17 líneas por segundo mientras se mantiene un botón.

### Brillo percibido (gamma)

El ojo no percibe la luz de forma lineal: es mucho más sensible a los cambios con poca luz que con mucha. En teoría, por eso, la rampa lineal del ciclo de trabajo debería verse como un aumento rápido al principio y casi plano al final. La forma habitual de compensarlo es una **corrección gamma**: elevar el nivel a una potencia (~2.2) antes de aplicarlo, por ejemplo con una tabla de 1024 valores precalculados.

No se implementó porque la práctica pide subir el brillo, igual que en la versión del compañero. En la prueba, a simple vista, el brillo se vio subir de forma gradual y caer de golpe al volver a 0; la saturación esperada no fue evidente.

### Resultados

Probado en la placa con un script de medición (la misma lógica más cronómetros), manteniendo primero el botón 17 y luego el 18:

| Qué | Predicción | Medido |
|---|---|---|
| Frecuencia PWM | 5000 Hz | 5000 Hz en los dos canales (`pwm.freq()`) |
| Duración de cada vuelta | 5 ms + trabajo | 5.75 ms en promedio, máximo 7.0 ms (11 161 vueltas) |
| Rampa completa | ~6–7 s | Azul: 5.9 s. Rojo: 8.1 s (el botón se soltó un momento a mitad de la rampa) |
| Vuelta a 0 | Sí | Sí: los dos colores pasaron de 100 % a 0 % |
| Tiempo de cada `print` | — | Máximo 0.19 ms: no afecta la rampa |
| Colores independientes | Sí | El rojo se quedó fijo en 28 % mientras subía el azul |
| Brillo percibido | Casi al máximo desde ~30 % | Se vio subir gradual; la saturación no fue evidente a simple vista |

La predicción de la duración fue un poco alta: el trabajo de cada vuelta (dos `duty_u16`, el `format` y la comparación) suma solo ~0.75 ms. Con 1024 × 5.75 ms = 5.89 s, el cálculo coincide con lo medido en el azul.
## Práctica 6b: potenciómetro que controla el brillo PWM

```powershell
py -3.12 -m mpremote connect COM7 run lab6b_pwm_pot/main.py
```

Al girar el potenciómetro, el brillo del rojo del LED RGB va de apagado a máximo. Cada 50 ms se lee el ADC, se aplica al PWM y se imprime la lectura.

```
Pot: 41% | PWM: 26843
```

La parte del PWM (frecuencia, ciclo de trabajo, `duty_u16`) es la misma de la [práctica 6a](#qué-es-pwm); la del ADC (atenuación, `read_uv`), la de la [práctica 5](#código-bloque-por-bloque-5).

### Código, bloque por bloque

**Constantes**

| Constante | Valor | Por qué |
|---|---|---|
| `RED_PIN` | `13` | Rojo del LED RGB |
| `POT_PIN` | `35` | Cursor (pin central) del potenciómetro. ADC1 canal 7, solo entrada |
| `PWM_FREQ_HZ` | `5000` | Igual que en la 6a |
| `U16_MAX` | `65535` | Escala completa de `read_u16()` y de `duty_u16()` |
| `PERCENT` | `100` | Escala del porcentaje que se imprime |
| `READ_PERIOD_MS` | `50` | 20 lecturas por segundo, igual que el compañero: el LED responde sin retraso visible |

**El ciclo:** no tiene ningún `if`. Leer, aplicar, imprimir y esperar:

```python
value = pot.read_u16()
red.duty_u16(value)
```

### `read_u16()` y por qué no hay conversión

| Método | Rango | Comentario |
|---|---|---|
| `read()` | 0 a 4095 | Lo usa el compañero. Obsoleto (`deprecated`); 12 bits del ADC del ESP32 |
| `read_u16()` | 0 a 65535 | Estándar en todos los puertos. Es el valor crudo de 12 bits escalado a 16 bits, **sin calibrar** |
| `read_uv()` | Microvoltios | Calibrado con los datos de fábrica (eFuse). Es el que se usó en la práctica 5 para calcular temperatura |

El compañero lee 0–4095 y lo divide entre 4 para llegar a 0–1023, el rango de `duty()`. Aquí la entrada (`read_u16`) y la salida (`duty_u16`) usan la misma escala de 16 bits, así que la lectura se pasa directo: 0 apaga el LED y 65535 lo deja siempre encendido. Para controlar un brillo no hace falta calibrar, solo que el valor recorra todo el rango.

### El porcentaje no es el voltaje

Con la perilla quieta, `read_u16()` dio 8706 (13.3 % de la escala). Si fuera lineal sobre 3.3 V, serían ~0.44 V, pero `read_uv()` midió **590 mV**. La diferencia es que `read_u16()` no está calibrado: no incluye el desfase de ~142 mV que sí corrige `read_uv()` (el mismo piso de la práctica 5). Por eso el porcentaje impreso es **de la escala del ADC**, no del voltaje ni del ángulo de la perilla.

### Zonas muertas en los extremos

El ADC del ESP32 no es lineal cerca de 0 V ni arriba de ~3.1 V:

- **Abajo:** por debajo de ~142 mV el ADC ya marca 0, así que el principio del giro deja el LED apagado.
- **Arriba:** el ADC se satura antes de 3.3 V, así que el final del giro deja el LED al máximo.

En la prueba aparecieron las dos (lecturas en 0 y en 65535 exactos en cada tope). Su tamaño en grados de giro **no se midió**, porque las lecturas en los extremos mezclan la zona muerta con el tiempo que la perilla estuvo quieta en el tope.

### Resultados

Probado en la placa con un script de medición: 5 s con la perilla quieta y 60 s girando de tope a tope.

| Qué | Predicción | Medido |
|---|---|---|
| Tiempo de `read_u16()` | 50–100 µs | **55 µs** |
| Ruido con la perilla quieta | ~±1 % | 8466 a 8850: **±0.3 %** (rango de 384 sobre 65535) |
| Mínimo | 0 | 0, en los 4 topes inferiores |
| Máximo | 65535 o cerca | 65535 exacto, en los 4 topes superiores |
| Voltaje en los extremos (`read_uv`) | ~142 mV / ~3.1 V | 142 mV / 3.15 V |
| Zonas muertas | Existen | Existen; tamaño no medido (ver arriba) |
| Respuesta del LED | Sigue la perilla | "Funciona perfectamente" (observado a simple vista) |

El ruido fue menor que el predicho (que se basó en los ±17 mV de la práctica 5); no se investigó la causa.
## Práctica 7: clase `Gpio`

```powershell
py -3.12 -m mpremote connect COM7 run lab7_gpio_class/main.py
```

Una sola clase, `Gpio`, cubre los cuatro usos de un pin de las prácticas anteriores:

| Modo | Constructor | Antes se usó en |
|---|---|---|
| Salida digital | `Gpio.digital_out(pin)` | Prácticas 1, 2a, 2b |
| Salida PWM | `Gpio.pwm_out(pin, freq)` | Prácticas 6a, 6b |
| Entrada por polling | `Gpio.input_poll(pin)` | Prácticas 2a, 2b, 3, 5 |
| Entrada por interrupción | `Gpio.input_irq(pin, handler)` | Práctica 4 |

La demo usa los cuatro a la vez:

- **Botón 17 (polling):** cada pulsación prende o apaga el LED de la placa.
- **Botón 18 (interrupción):** cada pulsación sube el brillo del rojo un 10 %; después del 100 % vuelve a 0 %.

```
Red: 10 %
Red: 20 %
```

### La clase

```python
class Gpio:
    def __init__(self, pin_or_pwm):
        self._pin_or_pwm = pin_or_pwm
        self._level = 0
```

**`__init__`** es el constructor: Python lo llama solo cada vez que se crea un objeto. Guarda dos atributos:

| Atributo | Qué guarda |
|---|---|
| `self._pin_or_pwm` | El objeto de MicroPython que hace el trabajo: un `Pin` (salida digital o entrada) o un `PWM`; de ahí el nombre |
| `self._level` | El paso de brillo actual (0 a 10). Solo se usa en modo PWM |

En Python los atributos no se declaran en la clase como en C++ (`Pin* pin_or_pwm;`): existen desde que se les asigna un valor, normalmente en `__init__`.

**`self`** es el objeto sobre el que se trabaja, como `this` en C++. En Python se escribe siempre como primer parámetro de cada método; al llamar `led.toggle()`, Python pasa `led` como `self`.

### `@classmethod`: constructores con nombre

Python no tiene sobrecarga: una clase solo puede tener un `__init__` (si se escriben dos, el segundo reemplaza al primero sin avisar). Para tener "varios constructores" se usan métodos de clase:

```python
@classmethod
def digital_out(cls, pin_id):
    return cls(Pin(pin_id, Pin.OUT, value=0))
```

| Parte | Qué es | En C++ sería |
|---|---|---|
| `@classmethod` | Decorador: una etiqueta que hace que el método pertenezca a la clase y no a un objeto | `static` |
| `cls` | Primer parámetro; Python lo llena solo con la clase (`Gpio`) | El nombre de la clase |
| `cls(...)` | Crea un objeto nuevo y llama a `__init__` | `Gpio(...)` |

Qué pasa al escribir `led = Gpio.digital_out(2)`:

1. Python llama a `digital_out` con `cls = Gpio` y `pin_id = 2`.
2. Se crea `Pin(2, Pin.OUT, value=0)`.
3. `cls(...)` crea el objeto `Gpio`; `__init__` guarda el `Pin` en `self._pin_or_pwm`.
4. Se devuelve el objeto y queda en `led`.

Cada constructor crea lo que su modo necesita (un `Pin` de salida, un `PWM`, un `Pin` de entrada con pull-up, o uno con interrupción) y se lo entrega a `__init__`. Por eso no hace falta ningún `if` para elegir el modo.

### Los guiones bajos

| Forma | Ejemplo | Significado | ¿Python lo hace cumplir? |
|---|---|---|---|
| `nombre` | `toggle` | Público | — |
| `_nombre` | `_pin_or_pwm`, `_level` | Interno: "no usar desde fuera de la clase", como `private` en C++ | No, es solo una convención; `led._pin_or_pwm` funciona |
| `__nombre__` | `__init__` | Nombre reservado que Python llama solo en momentos específicos | Sí: el constructor tiene que llamarse exactamente `__init__` |

Python no tiene compilador que revise tipos ni acceso: todo se resuelve al ejecutar.

### Métodos

| Método | Para qué modo | Qué hace |
|---|---|---|
| `toggle()` | Salida digital | Invierte el nivel del pin (`Pin.toggle()`) |
| `step()` | Salida PWM | Sube un paso de brillo; después de 100 % vuelve a 0 con `%`, como en la [práctica 6a](#práctica-6a-brillo-pwm-que-sube-mientras-se-mantiene-un-botón). Devuelve el paso nuevo para imprimirlo |
| `value()` | Entradas | Lee el botón: 0 presionado, 1 suelto |

`LEVELS = 11` da los pasos 0 %, 10 %, …, 100 %. El brillo se escala igual que en la 6a: `nivel * 65535 // 10`.

### La demo

Todo lo que usa la demo ya estaba probado en prácticas anteriores; solo cambia que ahora pasa por la clase:

- **El manejador de la interrupción** es el de la [práctica 4](#práctica-4-interrupción-que-activa-o-detiene-el-parpadeo) línea por línea: ambos flancos, ventana antirrebote de 200 ms y el soltar solo reinicia la ventana. La única diferencia es la acción final: en vez de cambiar `blinking`, llama a `red.step()`.
- **El ciclo `while`** es el de la [práctica 2a](#práctica-2a-botón-toggle): lee cada 30 ms y hace toggle en el flanco de bajada, ahora con `poll_button.value()` y `led.toggle()`.

`red` se crea antes que `irq_button` porque el manejador usa `red`: si la interrupción se activara antes de que `red` existiera, fallaría.

### Diferencias con la versión del compañero

| Tema | Compañero | Esta versión | Por qué |
|---|---|---|---|
| Elegir el modo | Los constructores pasan un texto (`"digital_out"`, `"pwm"`…) y `__init__` lo compara en una cadena `if/elif` | Cada constructor crea directamente su `Pin` o `PWM` | Las reglas de estilo no permiten `elif`; el resultado es el mismo |
| Lógica invertida | Parámetro `inv_logic` | No incluida | El LED de la placa y el RGB (cátodo común) encienden con 1 |
| Brillo | `fade()` con `duty()` de 0 a 1023, pasos de 100 | `step()` con `duty_u16()`, pasos de 10 % | Igual que en las prácticas 6a y 6b |
| Antirrebote del polling | `sleep_ms(300)` después de cada toggle | Detección de flanco cada 30 ms | La de la práctica 2a; no bloquea el ciclo |
| Antirrebote de la interrupción | Solo flanco de bajada, ventana de 400 ms | Ambos flancos, ventana de 200 ms y revisión del nivel | La versión de la práctica 4, que filtró los rebotes al soltar |

### Preguntas sobre la clase

**¿Qué son los atributos y dónde están?** Son solo dos, `_pin_or_pwm` y `_level`, y se crean en `__init__`. Pertenecen **al objeto**, no a los métodos: los tres métodos usan el mismo par. Cada objeto tiene el suyo:

| Objeto | `_pin_or_pwm` | `_level` |
|---|---|---|
| `led` | `Pin(2, OUT)` | 0 (no se usa) |
| `red` | `PWM(Pin(13))` | cambia con cada pulsación |
| `poll_button` | `Pin(17, IN, PULL_UP)` | 0 (no se usa) |
| `irq_button` | `Pin(18, IN, PULL_UP)` con interrupción | 0 (no se usa) |

Por dentro, cada objeto guarda sus atributos en un diccionario propio (`led.__dict__`): `self._pin_or_pwm = pin_or_pwm` escribe la llave `"_pin_or_pwm"`, y `self._pin_or_pwm` la lee después. Si no lleva `self.` adelante, no es atributo.

**¿`pin_id`, `freq` y `handler` son atributos?** No. Son **parámetros** de los `@classmethod`: existen solo mientras el método corre. Se usan para crear el `Pin` o el `PWM` y se descartan; esos datos quedan dentro del `Pin`/`PWM` (el periférico ya quedó configurado). Igual con `pin_or_pwm`, el parámetro de `__init__`: desaparece al terminar, pero antes se guarda en `self._pin_or_pwm`.

| Tipo | Ejemplo | Dónde vive | Cuánto dura |
|---|---|---|---|
| Atributo | `self._level` | En el objeto | Mientras exista el objeto |
| Parámetro / variable local | `pin_id`, `level` en el manejador | En la función | Hasta que la función termina |

Por eso `_level` tiene que ser atributo: si fuera variable local de `step()`, empezaría en 0 en cada pulsación y el brillo nunca pasaría del 10 %.

**¿Todos los `def` son métodos?** Todos los que están **dentro** de la clase (con sangría bajo `class Gpio:`). Lo que decide es la sangría, no el decorador:

| Tipo | Cuáles | Primer parámetro | Se llama sobre |
|---|---|---|---|
| Constructor | `__init__` | `self` (el objeto nuevo) | Nadie lo llama directo: Python lo llama en `cls(...)` |
| Método de clase (`@classmethod`) | `digital_out`, `pwm_out`, `input_poll`, `input_irq` | `cls` (la clase) | La clase: `Gpio.digital_out(2)` |
| Método de instancia | `toggle`, `step`, `value` | `self` (el objeto) | Un objeto: `led.toggle()` |

`on_irq_button_change` **no** es método: está sin sangría, fuera de la clase. Es una función normal que se registra como manejador en el pin.

**¿Qué es `self`?** El objeto sobre el que se llama el método. `red.step()` es lo mismo que `Gpio.step(red)`: Python pasa el objeto de antes del punto como primer argumento. Así `step()` sabe de cuál objeto leer y escribir `_level`. En C++ es `this`, pero en Python hay que escribirlo como primer parámetro.

**¿Por qué `step()` sube de uno en uno?** Por `self._level = (self._level + 1) % LEVELS`: suma 1 al nivel guardado, `% 11` lo regresa a 0 después de 10, y el resultado se guarda otra vez en el objeto. La siguiente llamada parte del valor nuevo. Solo el manejador la llama, una vez por pulsación válida.

**¿De dónde viene `toggle`?** Hay dos con el mismo nombre:

```python
def toggle(self):               # Gpio.toggle: written here
    self._pin_or_pwm.toggle()   # Pin.toggle: comes from MicroPython
```

`Pin.toggle()` es de la clase `Pin` del módulo `machine` (`from machine import Pin, PWM`), escrita en C dentro del firmware. `Gpio.toggle()` no hace el trabajo: se lo **delega** al `Pin` que tiene guardado. Lo mismo `value()` (→ `Pin.value()`) y `step()` (→ `PWM.duty_u16()`).

**¿Cómo sabe Python que `_pin_or_pwm` es un `Pin`?** No lo sabe al escribir el código: lo averigua **al ejecutar** cada línea. Las variables no tienen tipo; los objetos sí (cada objeto sabe de qué clase es). En `self._pin_or_pwm.toggle()`:

1. `self` → el objeto `led`.
2. `._pin_or_pwm` → busca ese atributo en `led` y encuentra el `Pin` que guardó `__init__`.
3. `.toggle` → ese objeto es un `Pin`: busca `toggle` en la clase `Pin` y lo encuentra.
4. `()` → lo ejecuta.

Si `_pin_or_pwm` fuera un `PWM`, la misma línea buscaría `toggle` en `PWM`, no lo encontraría y fallaría con `AttributeError`. Esto se llama *duck typing*: importa que el objeto **tenga** el método cuando se le pide, no su tipo declarado.

| | C++ | Python |
|---|---|---|
| ¿Quién tiene el tipo? | La variable (`Pin* pin_or_pwm`) | El objeto |
| ¿Cuándo se decide qué `toggle` se llama? | Al compilar (o con `virtual`, al ejecutar) | Siempre al ejecutar |
| ¿Cuándo se detecta que no existe? | Al compilar | Al ejecutar esa línea |

**¿Cómo sabe el programa si un pin es entrada o salida?** No es implícito: se dice en cada constructor, con `Pin.OUT`, `Pin.IN, Pin.PULL_UP` o `PWM(...)`. MicroPython escribe esa configuración en los registros del GPIO (como `gpio_set_direction()` en ESP-IDF), y el pin queda así en el hardware. Lo que **no** guarda la clase es un atributo con el modo (el compañero sí tiene `self._mode`); el modo solo se nota en qué objeto quedó en `_pin_or_pwm`.

### Limitación conocida

Los cuatro objetos son de la misma clase, así que nada impide llamar un método que no corresponde a su modo, por ejemplo `led.step()` sobre una salida digital. No hay compilador que lo detecte: falla al ejecutarse, porque un `Pin` no tiene `duty_u16()`. La versión del compañero tiene la misma limitación. La alternativa sería una clase por modo (herencia), pero eso ya no es "una sola clase".

### Resultados

Probado en la placa con un script de medición (la misma lógica más contadores): 10 pulsaciones del botón 17 y luego 12 del botón 18.

| Qué | Predicción | Medido |
|---|---|---|
| Toggles del botón 17 (polling) | 10 | 10, sin dobles |
| LED de la placa al final | Apagado | Apagado |
| Pasos de brillo del botón 18 (interrupción) | 12 | 12, sin dobles |
| Brillo del rojo al final | 10 % (100 % → 0 % en la pulsación 11) | 10 % |
| Llamadas a la interrupción | ~24 (presionar y soltar) | 33: los 9 rebotes extra los descartó la ventana antirrebote |
| A simple vista | — | "Todo funcionó" |
## Práctica 8: múltiples controles por Wi‑Fi

Se necesitan **dos terminales** de VS Code, porque el servidor ocupa la primera mientras corre. Las dos son PowerShell, abiertas en la carpeta del repositorio. Para abrir la segunda:

| Forma | Cómo |
|---|---|
| Dividir (recomendada) | Ícono de **dividir terminal** en el panel de la terminal: las dos quedan lado a lado, servidor a un lado y cliente al otro |
| Botón `+` | Ícono **`+`** en el panel de la terminal; se cambia entre ellas en la lista de la derecha |
| Menú | **Terminal → Nueva terminal** |
| Atajo | `Ctrl + Shift + ñ` (teclado latino) o `` Ctrl + Shift + ` `` (teclado inglés) |

**Terminal 1: servidor en la ESP32.** Se queda corriendo y muestra `Cliente conectado: ...` con cada comando:

```powershell
py -3.12 -m mpremote connect COM7 run lab8_wifi_control/Wifi_AP.py
```

Debe imprimir `Modo AP activado...` y `Servidor TCP listo en IP: 192.168.4.1`.

**Conectar la PC:** en el ícono de Wi‑Fi de Windows, conectarse a **`EASO`** (contraseña `12121212`). Si Windows dice "Sin internet", mantenerse conectado: la red solo llega a la ESP32. Mientras tanto, la PC no tiene internet (salvo por cable).

**Terminal 2: cliente en la PC.** Escribir comandos (`PWM1 255`, `PWM2 50`, `ON`, `OFF`…) y `exit` para salir:

```powershell
py -3.12 lab8_wifi_control/EspControl2.py
```

**Al terminar:** detener el servidor (ver [Detener el servidor](#detener-el-servidor)) y volver a la red Wi‑Fi normal.

La ESP32 crea su propia red Wi‑Fi y un servidor TCP. El programa de la PC le manda comandos de texto y muestra la respuesta.

```
  PC (EspControl2.py)                        ESP32 (Wifi_AP.py)
  ───────────────────       Wi-Fi "EASO"     ──────────────────
  escribe "PWM1 255"  ──── TCP, puerto 80 ──▶  lee el texto
                                                rojo al máximo
  imprime la respuesta ◀── "PWM1 ajustado a 255"
```

| Comando | Qué hace | Respuesta |
|---|---|---|
| `PWM0 <0-255>` | Brillo del LED de la placa (GPIO 2) | `PWM0 ajustado a <valor>` |
| `PWM1 <0-255>` | Brillo del rojo (GPIO 13) | `PWM1 ajustado a <valor>` |
| `PWM2 <0-255>` | Brillo del verde (GPIO 12) | `PWM2 ajustado a <valor>` |
| `PWM3 <0-255>` | Brillo del azul (GPIO 14) | `PWM3 ajustado a <valor>` |
| `ON` / `OFF` | Enciende / apaga el LED del GPIO 23 | `LED encendido` / `LED apagado` |

El servidor `Wifi_AP.py` es el código de la diapositiva de la práctica. Por eso **no sigue las reglas de estilo** del resto del repositorio (usa `elif`, `else`, `try` y números sin constante) y sus mensajes están en español: se dejó igual para poder explicarlo tal cual se dio. Solo cambiaron los pines (ver abajo). El cliente `EspControl2.py` no venía en la diapositiva y sí sigue las reglas.

### Por qué cambiaron los pines

| Canal | Diapositiva | Aquí | Motivo |
|---|---|---|---|
| `PWM0` | 2 | 2 | LED de la placa, igual |
| `PWM1` | 4 | 13 | Rojo del RGB; en el 4 no hay nada conectado |
| `PWM2` | 16 | 12 | Verde del RGB; en el 16 no hay nada conectado. El 12 es pin de arranque, pero solo importa al encender: como salida después del arranque no hay problema |
| `PWM3` | 17 | 14 | Azul del RGB. **En el 17 está un botón a GND**: con el pin como salida en alto, presionar el botón hace un corto entre la salida y GND |
| `ON`/`OFF` | 5 | 23 | En el 5 no hay nada conectado; se agregó un LED (con su resistencia a GND) en el GPIO 23 para que el comando se vea |

### El servidor, bloque por bloque

**Modo Access Point**

```python
ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid="EASO", password="12121212", authmode=4)
```

| Elemento | Significado |
|---|---|
| `network.WLAN(network.AP_IF)` | Interfaz Wi‑Fi en modo **AP** (*Access Point*): la ESP32 crea la red, como un router. La alternativa es `STA_IF` (*station*): la ESP32 se conecta a una red que ya existe |
| `active(True)` | Enciende el radio Wi‑Fi |
| `essid` | Nombre de la red |
| `password` | Contraseña; WPA2 pide al menos 8 caracteres |
| `authmode=4` | Tipo de seguridad: `0` abierta, `1` WEP, `2` WPA‑PSK, `3` WPA2‑PSK, `4` WPA/WPA2‑PSK (acepta las dos) |
| `ap.ifconfig()[0]` | `ifconfig()` devuelve `(ip, máscara, gateway, dns)`; `[0]` es la IP. En modo AP siempre es `192.168.4.1` |

La ESP32 también reparte direcciones a quien se conecta (DHCP): la PC recibió `192.168.4.2`.

**Salidas PWM:** un diccionario relaciona el número de canal con su salida, así el comando `PWM2` se resuelve con `pwm_pins[2]`. Usa `duty()` (0 a 1023, ver [práctica 6a](#práctica-6a-brillo-pwm-que-sube-mientras-se-mantiene-un-botón)) a 1000 Hz, y todas empiezan en 0.

**El servidor TCP**

| Llamada | Qué hace |
|---|---|
| `socket.socket(AF_INET, SOCK_STREAM)` | Crea un *socket*: el extremo de una conexión de red. `AF_INET` = IPv4, `SOCK_STREAM` = TCP (conexión confiable y ordenada; la alternativa `SOCK_DGRAM` es UDP) |
| `s.bind(('0.0.0.0', 80))` | Lo asocia al puerto 80 en todas las interfaces (`0.0.0.0`). El 80 es el puerto de HTTP, pero aquí se usa para texto simple |
| `s.listen(1)` | Lo pone a escuchar; deja 1 conexión en espera mientras se atiende otra |
| `conn, addr = s.accept()` | **Se bloquea** hasta que un cliente se conecta. Devuelve un socket nuevo para hablar con ese cliente (`conn`) y su dirección (`addr` = IP y puerto) |
| `conn.recv(1024)` | Lee hasta 1024 bytes de lo que mandó el cliente |
| `.decode()` / `.encode()` | Por la red viajan bytes: `decode()` los pasa a texto y `encode()` el texto a bytes |
| `conn.send(...)` | Manda la respuesta |
| `conn.close()` | Cierra la conexión con ese cliente; el servidor vuelve a `accept()` y espera al siguiente |

Se atiende **un comando por conexión**: el cliente se conecta, manda, recibe y la conexión se cierra.

**Interpretar el comando `PWM`**

Con `"PWM1 255"`:

| Línea | Resultado | Para qué |
|---|---|---|
| `canal = int(request[3])` | `1` | El cuarto carácter (`P`=0, `W`=1, `M`=2, `1`=3) es el canal |
| `parts = request.split()` | `["PWM1", "255"]` | Separa por espacios |
| `valor = int(parts[1])` | `255` | El texto del valor a número |
| `valor = max(0, min(255, valor))` | `255` | Lo limita a 0..255: `999` queda en `255`, `-5` en `0` |
| `duty = int(valor * 1023 / 255)` | `1023` | Escala 0..255 al 0..1023 de `duty()` |
| `if canal in pwm_pins` | `True` | Revisa que el canal exista en el diccionario |

`parts` es una lista (lo más parecido a un array), pero `valor` es un solo número entero: `parts[1]` es el texto `"128"` y `int()` lo convierte.

**La validación de rango (*clamp*):** `max(0, min(255, valor))` se lee de adentro hacia afuera. `min(a, b)` devuelve el menor y `max(a, b)` el mayor; las comas separan dos argumentos, no es una lista.

1. `min(255, valor)` pone el **techo**: si `valor` pasa de 255, queda en 255.
2. `max(0, ...)` pone el **piso**: si queda por debajo de 0, queda en 0.
3. El resultado se guarda otra vez en `valor`.

| `valor` que llega | `min(255, valor)` | `max(0, ...)` | Final |
|---|---|---|---|
| `128` | 128 | 128 | 128, sin cambio |
| `999` | **255** | 255 | 255, recortado arriba |
| `-5` | −5 | **0** | 0, recortado abajo |

En C sería `if (valor > 255) valor = 255; if (valor < 0) valor = 0;`. El caso `-5` no se probó en la placa; `999` sí (respondió `ajustado a 255`).

El `try/except` atrapa cualquier error al interpretar, por ejemplo `int("abc")` o un comando sin valor (`parts[1]` no existe), y responde `Error en comando PWM` en lugar de detener el servidor.

**`ON` / `OFF`:** `"ON" in request` busca el texto en cualquier parte del comando. Como `PWM` se revisa primero, un comando `PWM...` nunca llega aquí. `Pin(23, Pin.OUT)` crea el pin como salida cada vez que se usa.

### El cliente

**Para qué sirve:** el servidor de la ESP32 no hace nada solo; espera conexiones en el puerto 80. Hace falta un **cliente** que se conecte y le mande el texto: esa es la mitad que corre en la PC. Es la misma relación que entre un navegador (cliente) y una página web (servidor).

| | Servidor (`Wifi_AP.py`) | Cliente (`EspControl2.py`) |
|---|---|---|
| Dónde corre | ESP32, con MicroPython | PC, con Python normal |
| Qué hace | Espera conexiones, lee el comando, mueve los PWMs y responde | Lee lo que se escribe, se conecta, lo manda e imprime la respuesta |
| Quién empieza | Espera | Inicia la conexión |

**¿Venía en la práctica?** No como código. La diapositiva solo trae el servidor y pide: *"crea un script de Python (llamado EspControl2.py) que haga tu PC cliente del ESP32 y que con ella mande los comandos requeridos para controlar los PWMs y leds"*. Escribirlo es parte de la práctica; por eso sí sigue las reglas de estilo del repositorio.

| Parte | Qué hace |
|---|---|
| `ESP32_IP = "192.168.4.1"` | La IP fija de la ESP32 en modo AP |
| `input("> ").strip()` | Lee un comando del teclado y quita espacios de los extremos |
| `socket.create_connection((ip, puerto), timeout=5)` | Crea el socket y se conecta en un paso. Si la ESP32 no responde en 5 s, lanza un error |
| `with ... as client:` | Cierra el socket solo al terminar el bloque, aunque haya error |
| `sendall()` | Manda todo el texto (`send()` podría mandar solo una parte) |
| `except OSError` | Sin conexión a `EASO`, servidor apagado o tiempo agotado: imprime el error y pide otro comando en vez de terminar |
| `exit` | Termina el programa |

**Cómo se comunican los dos programas.** No hay un "salto" de un archivo al otro: los dos corren al mismo tiempo, cada uno en su máquina, y en ciertas líneas **se quedan esperando** al otro. `accept()` y `recv()` son *bloqueantes*: detienen el programa en esa línea hasta que llega algo por la red. Cada línea del `try` del cliente tiene su pareja en el servidor:

| Paso | PC (`EspControl2.py`, dentro del `try`) | ESP32 (`Wifi_AP.py`) |
|---|---|---|
| 0 | `input()`: espera a que se escriba el comando | Detenida en `s.accept()`, esperando un cliente |
| 1 | `create_connection(...)` se conecta | `accept()` despierta y devuelve `conn, addr`; imprime `Cliente conectado` |
| 2 | `sendall(command.encode())` manda `b"PWM1 128"` | `conn.recv(1024)` recibe los bytes y `.decode()` los vuelve texto |
| 3 | `client.recv(...)` espera la respuesta | Interpreta el comando y ajusta el PWM |
| 4 | `recv` despierta con la respuesta | `conn.send(response.encode())` |
| 5 | Sale del `with` (cierra) e imprime la respuesta | `conn.close()` y vuelve a `s.accept()` |

Si la ESP32 no contesta (servidor apagado o PC fuera de `EASO`), el paso 1 espera hasta 5 s y lanza un error que atrapa `except OSError`: el `try` existe porque **la red puede fallar**, no por el comando.

### Detener el servidor

| Forma | Qué hacer | Qué pasa |
|---|---|---|
| `Ctrl+C` en la terminal 1 | Presionar `Ctrl+C` | Detiene el programa en la placa y cierra `mpremote`. Es la forma normal |
| Reiniciar la placa | `py -3.12 -m mpremote connect COM7 reset` o el botón **EN** | El servidor desaparece: `run` lo cargó solo en la RAM, no lo guardó en la placa |
| Desconectar el USB | — | Igual que reiniciar |

Si `Ctrl+C` no responde (el servidor está bloqueado en `accept()` esperando un cliente), cerrar la terminal y reiniciar la placa con el botón EN o con `reset`. Al reiniciar, el servidor no vuelve a arrancar solo, porque nunca se guardó en la placa.

### Resultados

Servidor corriendo en la placa; cliente ejecutado desde la PC conectada a `EASO`:

| Comando | Predicción | Respuesta recibida |
|---|---|---|
| `PWM1 255` | `PWM1 ajustado a 255` | `PWM1 ajustado a 255` |
| `PWM2 50` | `PWM2 ajustado a 50` | `PWM2 ajustado a 50` |
| `PWM3 999` | Se recorta: `ajustado a 255` | `PWM3 ajustado a 255` |
| `PWM7 100` | `Canal PWM inválido` | `Canal PWM inválido` |
| `PWM1 abc` | `Error en comando PWM` | `Error en comando PWM` |
| `ON` / `OFF` | `LED encendido` / `LED apagado` | `LED encendido` / `LED apagado` |
| `ON` / `OFF` con el LED en el GPIO 23 | El LED enciende y apaga | Funcionó (observado a simple vista, después de cambiar el pin 5 por el 23) |
| `hola` | `Comando no válido` | `Comando no válido` |
| `PWM0 128` | `PWM0 ajustado a 128` | `PWM0 ajustado a 128` |

- El servidor registró 17 conexiones (el cliente se corrió dos veces), todas desde `192.168.4.2`, cada una con un puerto distinto de la PC: el sistema operativo asigna un puerto temporal a cada conexión nueva.
- Los comandos inválidos no detuvieron el servidor.
- El tiempo de respuesta de cada comando no se midió.

