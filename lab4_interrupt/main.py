from machine import Pin
import time

LED_PIN = 2
BUTTON_PIN = 17
RELEASED = 1
DEBOUNCE_MS = 200
BLINK_HALF_PERIOD_MS = 500
POLL_MS = 10

led = Pin(LED_PIN, Pin.OUT, value=0)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

blinking = False
last_change_ms = 0


def on_button_change(pin):
    global blinking, last_change_ms
    now = time.ticks_ms()

    if time.ticks_diff(now, last_change_ms) < DEBOUNCE_MS:
        return

    last_change_ms = now

    if pin.value() == RELEASED:
        return

    blinking = (blinking == False)


button.irq(handler=on_button_change, trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING)

next_toggle_ms = time.ticks_ms()

while True:
    now = time.ticks_ms()

    if blinking == False:
        led.off()
        next_toggle_ms = now
        time.sleep_ms(POLL_MS)
        continue

    if time.ticks_diff(now, next_toggle_ms) >= 0:
        led.toggle()
        next_toggle_ms = time.ticks_add(next_toggle_ms, BLINK_HALF_PERIOD_MS)

    time.sleep_ms(POLL_MS)
