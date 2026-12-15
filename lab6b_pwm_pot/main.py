"""Lab 6b: a potentiometer sets the brightness of the red RGB LED."""
from machine import Pin, PWM, ADC
import time

# Red of the RGB LED (common cathode)
RED_PIN = 13
# Potentiometer wiper; ADC1 channel 7
POT_PIN = 35

# PWM frequency, far above what the eye can see flicker
PWM_FREQ_HZ = 5000
# Full scale of read_u16() and duty_u16()
U16_MAX = 65535
# Scale for the printed percentage
PERCENT = 100
# Read and update period: 20 times per second
READ_PERIOD_MS = 50

# PWM output starting off
red = PWM(Pin(RED_PIN), freq=PWM_FREQ_HZ, duty_u16=0)
# 11 dB attenuation: reads up to about 3.1 V
pot = ADC(Pin(POT_PIN), atten=ADC.ATTN_11DB)

while True:
    # Same 0..65535 scale on both sides: no conversion needed
    value = pot.read_u16()
    red.duty_u16(value)
    print("Pot: {}% | PWM: {}".format(value * PERCENT // U16_MAX, value))
    time.sleep_ms(READ_PERIOD_MS)
