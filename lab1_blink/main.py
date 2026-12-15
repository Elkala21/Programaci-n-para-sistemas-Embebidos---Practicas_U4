"""Lab 1: blinks the on-board LED forever with a while True loop."""
from machine import Pin
import time

# On-board LED of the DevKit, active high
LED_PIN = 2
# Time the LED stays on, in ms
ON_TIME_MS = 1000
# Time the LED stays off, in ms
OFF_TIME_MS = 1000

# Push-pull output, starting low so the LED does not flash at boot
led = Pin(LED_PIN, Pin.OUT, value=0)

# Superloop: everything above runs once, this block repeats forever
while True:
    led.on()
    time.sleep_ms(ON_TIME_MS)
    led.off()
    time.sleep_ms(OFF_TIME_MS)
