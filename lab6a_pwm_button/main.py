"""Lab 6a: holding a button raises the brightness of one RGB LED color."""
from machine import Pin, PWM
import time

# RGB LED colors used (common cathode); GPIO12 (green) is a strapping pin, left out
RED_PIN = 13
BLUE_PIN = 14
# Buttons wired to GND, read with the internal pull-up
RED_BUTTON_PIN = 17
BLUE_BUTTON_PIN = 18
# Level of the button pin when pressed (connected to GND)
PRESSED = 0

# PWM frequency, far above what the eye can see flicker
PWM_FREQ_HZ = 5000
# Full scale of duty_u16(): 65535 is always on
DUTY_U16_MAX = 65535
# Brightness steps of the ramp, 0 to 1023
LEVELS = 1024
# Time per step: about 6 s for the full ramp
STEP_MS = 5
# Scale for the printed percentage
PERCENT = 100

# PWM outputs starting off
red = PWM(Pin(RED_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
blue = PWM(Pin(BLUE_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
red_button = Pin(RED_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
blue_button = Pin(BLUE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# Current brightness step of each color
red_level = 0
blue_level = 0
# Last printed line, to print only on change
last_text = ""

while True:
    # One step per loop while held; % wraps the maximum back to 0
    if red_button.value() == PRESSED:
        red_level = (red_level + 1) % LEVELS
    if blue_button.value() == PRESSED:
        blue_level = (blue_level + 1) % LEVELS

    # Scale 0..1023 to 0..65535
    red.duty_u16(red_level * DUTY_U16_MAX // (LEVELS - 1))
    blue.duty_u16(blue_level * DUTY_U16_MAX // (LEVELS - 1))

    text = "Red: {}% | Blue: {}%".format(
        red_level * PERCENT // (LEVELS - 1), blue_level * PERCENT // (LEVELS - 1)
    )
    if text != last_text:
        print(text)
        last_text = text

    time.sleep_ms(STEP_MS)
