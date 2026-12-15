from machine import Pin, PWM
import time

RED_PIN = 13
BLUE_PIN = 14
RED_BUTTON_PIN = 17
BLUE_BUTTON_PIN = 18
PRESSED = 0

PWM_FREQ_HZ = 5000
DUTY_U16_MAX = 65535
LEVELS = 1024
STEP_MS = 5
PERCENT = 100

red = PWM(Pin(RED_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
blue = PWM(Pin(BLUE_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
red_button = Pin(RED_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
blue_button = Pin(BLUE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

red_level = 0
blue_level = 0
last_text = ""

while True:
    if red_button.value() == PRESSED:
        red_level = (red_level + 1) % LEVELS
    if blue_button.value() == PRESSED:
        blue_level = (blue_level + 1) % LEVELS

    red.duty_u16(red_level * DUTY_U16_MAX // (LEVELS - 1))
    blue.duty_u16(blue_level * DUTY_U16_MAX // (LEVELS - 1))

    text = "Red: {}% | Blue: {}%".format(
        red_level * PERCENT // (LEVELS - 1), blue_level * PERCENT // (LEVELS - 1)
    )
    if text != last_text:
        print(text)
        last_text = text

    time.sleep_ms(STEP_MS)
