# Prácticas U4: MicroPython en ESP32

Prácticas de la unidad 4 de **Programación para Sistemas Embebidos**, escritas en MicroPython para un ESP32 DevKit.

| # | Práctica | Carpeta | Estado |
|---|---|---|---|
| 1 | Parpadeo de un LED con `while True` | [`lab1_blink`](lab1_blink/main.py) | ✅ |
| 2a | Un botón enciende y apaga el LED (toggle) | `lab2a_toggle` | Pendiente |
| 2b | Dos botones: uno enciende, otro apaga | `lab2b_two_buttons` | Pendiente |
| 3 | OLED muestra el estado de un botón; otro botón invierte los colores | `lab3_oled` | Pendiente |
| 4 | Interrupción que activa o desactiva el parpadeo | `lab4_interrupt` | Pendiente |
| 5 | Lectura de NTC y LDR por ADC mientras se presiona un botón | `lab5_sensors` | Pendiente |
| 6a | Brillo PWM que sube mientras se mantiene un botón | `lab6a_pwm_button` | Pendiente |
| 6b | Potenciómetro (ADC) que controla el brillo PWM | `lab6b_pwm_pot` | Pendiente |
| 7 | Clase `Gpio`: salida digital, PWM, entrada por polling y por interrupción | `lab7_gpio_class` | Pendiente |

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
| NTC 10 kΩ | 32 | ADC1 |
| Potenciómetro | 35 | ADC1, solo entrada |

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
