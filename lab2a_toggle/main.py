from machine import Pin
import time

LED_PIN = 2
BUTTON_PIN = 17
PRESSED = 0
RELEASED = 1
POLL_MS = 30

led = Pin(LED_PIN, Pin.OUT, value=0)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

previous = RELEASED

while True:
    current = button.value()

    if current == PRESSED and previous == RELEASED:
        led.toggle()

    previous = current
    time.sleep_ms(POLL_MS)
