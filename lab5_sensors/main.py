from machine import Pin, ADC
import math
import time

LED_PIN = 2
BUTTON_PIN = 17
RELEASED = 1
POLL_MS = 30
READ_PERIOD_MS = 500

LDR_PIN = 34
NTC_PIN = 32
UV_PER_MV = 1000
UV_PER_V = 1000000

SUPPLY_V = 3.3
FIXED_RESISTOR_OHM = 10000
NTC_R0_OHM = 3540
NTC_T0_K = 291.65
NTC_BETA = 3950
KELVIN_OFFSET = 273.15
NTC_MIN_V = 0.2
NTC_MAX_V = 3.2

led = Pin(LED_PIN, Pin.OUT, value=0)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
ldr_adc = ADC(Pin(LDR_PIN), atten=ADC.ATTN_11DB)
ntc_adc = ADC(Pin(NTC_PIN), atten=ADC.ATTN_11DB)


def read_temperature_c():
    voltage = ntc_adc.read_uv() / UV_PER_V

    if voltage < NTC_MIN_V or voltage > NTC_MAX_V:
        return None

    resistance = FIXED_RESISTOR_OHM * (SUPPLY_V - voltage) / voltage
    inverse_t = 1 / NTC_T0_K + math.log(resistance / NTC_R0_OHM) / NTC_BETA
    return 1 / inverse_t - KELVIN_OFFSET


print("Hold the button to read the sensors")

while True:
    if button.value() == RELEASED:
        led.off()
        time.sleep_ms(POLL_MS)
        continue

    led.on()
    ldr_mv = ldr_adc.read_uv() // UV_PER_MV
    temperature = read_temperature_c()

    temperature_text = "out of range"

    if temperature is not None:
        temperature_text = "{:.1f} C".format(temperature)

    print("LDR:", ldr_mv, "mV | NTC:", temperature_text)
    time.sleep_ms(READ_PERIOD_MS)
