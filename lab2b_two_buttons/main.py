from machine import Pin
import time

LED_PIN = 2
ON_BUTTON_PIN = 17
OFF_BUTTON_PIN = 18
PRESSED = 0
RELEASED = 1
POLL_MS = 30

led = Pin(LED_PIN, Pin.OUT, value=0)
on_button = Pin(ON_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
off_button = Pin(OFF_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

while True:
    on_level = on_button.value()
    off_level = off_button.value()

    if on_level == PRESSED and off_level == RELEASED:
        led.on()

    if off_level == PRESSED:
        led.off()

    time.sleep_ms(POLL_MS)
