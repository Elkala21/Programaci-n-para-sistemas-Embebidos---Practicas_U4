"""Lab 2a: each press of the button toggles the on-board LED."""
from machine import Pin
import time

# On-board LED of the DevKit, active high
LED_PIN = 2
# Button wired to GND, read with the internal pull-up
BUTTON_PIN = 17
# Level of the button pin when pressed (connected to GND)
PRESSED = 0
# Level of the button pin when released (pull-up to 3.3 V)
RELEASED = 1
# Read period, longer than the contact bounce, so each press is seen once
POLL_MS = 30

# Push-pull output, starting low so the LED does not flash at boot
led = Pin(LED_PIN, Pin.OUT, value=0)
# Input with internal pull-up: reads 1 released, 0 pressed
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# Level of the button in the previous read
previous = RELEASED

while True:
    current = button.value()

    # Falling edge: released in the previous read, pressed now
    if current == PRESSED and previous == RELEASED:
        led.toggle()

    previous = current
    time.sleep_ms(POLL_MS)
