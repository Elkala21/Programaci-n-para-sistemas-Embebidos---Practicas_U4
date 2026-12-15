"""Lab 5: reads the LDR and the NTC through the ADC while the button is held."""
from machine import Pin, ADC
import math
import time

# On-board LED of the DevKit, lit while reading
LED_PIN = 2
# Button wired to GND, read with the internal pull-up
BUTTON_PIN = 17
# Level of the button pin when released
RELEASED = 1
# Button check period while released
POLL_MS = 30
# Time between readings while the button is held
READ_PERIOD_MS = 500

# ADC1 pins: channel 6 (LDR) and channel 4 (NTC)
LDR_PIN = 34
NTC_PIN = 32
# Microvolts per millivolt and per volt
UV_PER_MV = 1000
UV_PER_V = 1000000

# NTC divider: 3V3 -> NTC -> GPIO 32 -> fixed resistor -> GND
SUPPLY_V = 3.3
FIXED_RESISTOR_OHM = 10000
# Calibration point: NTC resistance measured at 18.5 C room temperature
NTC_R0_OHM = 3540
NTC_T0_K = 291.65
# Beta constant of the NTC (typical value, not measured)
NTC_BETA = 3950
KELVIN_OFFSET = 273.15
# Valid voltage range; read_uv() gives about 142 mV with the pin at 0 V
NTC_MIN_V = 0.2
NTC_MAX_V = 3.2

# Push-pull output, starting low so the LED does not flash at boot
led = Pin(LED_PIN, Pin.OUT, value=0)
# Input with internal pull-up: reads 1 released, 0 pressed
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
# 11 dB attenuation: input range up to about 3.1 V
ldr_adc = ADC(Pin(LDR_PIN), atten=ADC.ATTN_11DB)
ntc_adc = ADC(Pin(NTC_PIN), atten=ADC.ATTN_11DB)


# Returns the NTC temperature in C, or None if the voltage is out of range
def read_temperature_c():
    # read_uv() is calibrated with the eFuse reference of the chip
    voltage = ntc_adc.read_uv() / UV_PER_V

    # Disconnected or shorted NTC: no valid temperature
    if voltage < NTC_MIN_V or voltage > NTC_MAX_V:
        return None

    # Divider with the NTC on the 3V3 side
    resistance = FIXED_RESISTOR_OHM * (SUPPLY_V - voltage) / voltage
    # Beta equation: 1/T = 1/T0 + ln(R/R0)/B
    inverse_t = 1 / NTC_T0_K + math.log(resistance / NTC_R0_OHM) / NTC_BETA
    return 1 / inverse_t - KELVIN_OFFSET


print("Hold the button to read the sensors")

while True:
    # Released: LED off, check again soon
    if button.value() == RELEASED:
        led.off()
        time.sleep_ms(POLL_MS)
        continue

    led.on()
    # Integer division: whole millivolts
    ldr_mv = ldr_adc.read_uv() // UV_PER_MV
    temperature = read_temperature_c()

    temperature_text = "out of range"

    if temperature is not None:
        temperature_text = "{:.1f} C".format(temperature)

    print("LDR:", ldr_mv, "mV | NTC:", temperature_text)
    time.sleep_ms(READ_PERIOD_MS)
