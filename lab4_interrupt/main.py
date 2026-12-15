"""Lab 4: a button interrupt starts and stops the blinking of the on-board LED."""
from machine import Pin
import time

# On-board LED of the DevKit, active high
LED_PIN = 2
# Button wired to GND, read with the internal pull-up
BUTTON_PIN = 17
# Level of the button pin when released
RELEASED = 1
# Changes closer than this to the last accepted one are bounces
DEBOUNCE_MS = 200
# Time between LED changes while blinking (period 1 s)
BLINK_HALF_PERIOD_MS = 500
# Wake-up period of the main loop: maximum reaction delay
POLL_MS = 10

# Push-pull output, starting low so the LED does not flash at boot
led = Pin(LED_PIN, Pin.OUT, value=0)
# Input with internal pull-up: reads 1 released, 0 pressed
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# Flag shared with the interrupt: True while the LED blinks
blinking = False
# Time of the last button change that passed the debounce
last_change_ms = 0


# Interrupt handler, called on every edge of the button (press and release)
def on_button_change(pin):
    # global: these assignments change the module variables, not new locals
    global blinking, last_change_ms
    now = time.ticks_ms()

    # Bounce: too close to the last accepted change
    if time.ticks_diff(now, last_change_ms) < DEBOUNCE_MS:
        return

    # Any accepted change, also a release, restarts the debounce window
    last_change_ms = now

    # A release only restarts the window; it does not toggle
    if pin.value() == RELEASED:
        return

    # Toggle the flag without the not operator
    blinking = (blinking == False)


# Soft interrupt (the only kind for pins on this port) on both edges
button.irq(handler=on_button_change, trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING)

# Time of the next LED change while blinking
next_toggle_ms = time.ticks_ms()

while True:
    now = time.ticks_ms()

    # Stopped: LED off, and the next start toggles right away
    if blinking == False:
        led.off()
        next_toggle_ms = now
        time.sleep_ms(POLL_MS)
        continue

    # Next change scheduled from the ideal time, so delays do not accumulate
    if time.ticks_diff(now, next_toggle_ms) >= 0:
        led.toggle()
        next_toggle_ms = time.ticks_add(next_toggle_ms, BLINK_HALF_PERIOD_MS)

    time.sleep_ms(POLL_MS)
