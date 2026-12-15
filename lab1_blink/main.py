from machine import Pin
import time

LED_PIN = 2
ON_TIME_MS = 1000
OFF_TIME_MS = 1000

led = Pin(LED_PIN, Pin.OUT, value=0)

while True:
    led.on()
    time.sleep_ms(ON_TIME_MS)
    led.off()
    time.sleep_ms(OFF_TIME_MS)
