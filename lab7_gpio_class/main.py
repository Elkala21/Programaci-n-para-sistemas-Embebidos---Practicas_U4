"""Lab 7: one Gpio class for digital output, PWM output, polling input and interrupt input."""
from machine import Pin, PWM
import time

# On-board LED (active high) and red of the RGB LED
LED_PIN = 2
RED_PIN = 13
# Button read by polling and button read by interrupt, both wired to GND
POLL_BUTTON_PIN = 17
IRQ_BUTTON_PIN = 18
# Button levels with the internal pull-up
PRESSED = 0
RELEASED = 1

# PWM frequency, far above what the eye can see flicker
PWM_FREQ_HZ = 5000
# Full scale of duty_u16()
U16_MAX = 65535
# Brightness steps: 0%, 10%, ..., 100%
LEVELS = 11
# Scale for the printed percentage
PERCENT = 100

# Polling period, longer than the contact bounce (lab 2a)
POLL_MS = 30
# Changes closer than this to the last accepted one are bounces (lab 4)
DEBOUNCE_MS = 200


class Gpio:
    # Constructor: stores the object that does the work (Pin or PWM)
    def __init__(self, pin_or_pwm):
        self._pin_or_pwm = pin_or_pwm
        # Brightness step, used only in PWM mode
        self._level = 0

    # Alternative constructors, one per mode; cls is the Gpio class
    @classmethod
    def digital_out(cls, pin_id):
        return cls(Pin(pin_id, Pin.OUT, value=0))

    @classmethod
    def pwm_out(cls, pin_id, freq):
        return cls(PWM(Pin(pin_id), freq=freq, duty_u16=0))

    @classmethod
    def input_poll(cls, pin_id):
        return cls(Pin(pin_id, Pin.IN, Pin.PULL_UP))

    # Input with the handler attached on both edges, as in lab 4
    @classmethod
    def input_irq(cls, pin_id, handler):
        pin = Pin(pin_id, Pin.IN, Pin.PULL_UP)
        pin.irq(handler=handler, trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING)
        return cls(pin)

    # Digital output: invert the level
    def toggle(self):
        self._pin_or_pwm.toggle()

    # PWM output: next brightness step, back to 0 after the maximum
    def step(self):
        self._level = (self._level + 1) % LEVELS
        self._pin_or_pwm.duty_u16(self._level * U16_MAX // (LEVELS - 1))
        return self._level

    # Input: 0 pressed, 1 released
    def value(self):
        return self._pin_or_pwm.value()


# Time of the last button change that passed the debounce
last_change_ms = 0


# Interrupt handler of lab 4; the action is now a brightness step
def on_irq_button_change(pin):
    global last_change_ms
    now = time.ticks_ms()

    # Bounce: too close to the last accepted change
    if time.ticks_diff(now, last_change_ms) < DEBOUNCE_MS:
        return

    last_change_ms = now

    # A release only restarts the debounce window
    if pin.value() == RELEASED:
        return

    level = red.step()
    print("Red:", level * PERCENT // (LEVELS - 1), "%")


# One object per mode; red exists before the interrupt can call it
led = Gpio.digital_out(LED_PIN)
red = Gpio.pwm_out(RED_PIN, PWM_FREQ_HZ)
poll_button = Gpio.input_poll(POLL_BUTTON_PIN)
irq_button = Gpio.input_irq(IRQ_BUTTON_PIN, on_irq_button_change)

# Level of the polling button in the previous read
previous = RELEASED

# Polling loop of lab 2a: toggle on the falling edge
while True:
    current = poll_button.value()

    if current == PRESSED and previous == RELEASED:
        led.toggle()

    previous = current
    time.sleep_ms(POLL_MS)
