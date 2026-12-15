from machine import Pin, PWM, ADC
import time

RED_PIN = 13
POT_PIN = 35

PWM_FREQ_HZ = 5000
U16_MAX = 65535
PERCENT = 100
READ_PERIOD_MS = 50

red = PWM(Pin(RED_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
pot = ADC(Pin(POT_PIN), atten=ADC.ATTN_11DB)

while True:
    value = pot.read_u16()
    red.duty_u16(value)
    print("Pot: {}% | PWM: {}".format(value * PERCENT // U16_MAX, value))
    time.sleep_ms(READ_PERIOD_MS)
