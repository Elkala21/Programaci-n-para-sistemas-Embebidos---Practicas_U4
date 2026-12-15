"""Lab 2b: one button turns the on-board LED on, another one turns it off."""
from machine import Pin
import time

# On-board LED of the DevKit, active high
LED_PIN = 2
# Button that turns the LED on, wired to GND
ON_BUTTON_PIN = 17
# Button that turns the LED off, wired to GND
OFF_BUTTON_PIN = 18
# Level of a button pin when pressed (connected to GND)
PRESSED = 0
# Level of a button pin when released (pull-up to 3.3 V)
RELEASED = 1
# Read period of the buttons
POLL_MS = 30

# Push-pull output, starting low so the LED does not flash at boot
led = Pin(LED_PIN, Pin.OUT, value=0)
# Inputs with internal pull-up: read 1 released, 0 pressed
on_button = Pin(ON_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
off_button = Pin(OFF_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

while True:
    # Read both buttons once, so both checks use the same reading
    on_level = on_button.value()
    off_level = off_button.value()

    # Turn on only if the off button is not pressed: off has priority
    if on_level == PRESSED and off_level == RELEASED:
        led.on()

    if off_level == PRESSED:
        led.off()

    time.sleep_ms(POLL_MS)
