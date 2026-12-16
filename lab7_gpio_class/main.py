from machine import Pin, PWM
import time

LED_PIN = 2
RED_PIN = 13
POLL_BUTTON_PIN = 17
IRQ_BUTTON_PIN = 18
PRESSED = 0
RELEASED = 1

PWM_FREQ_HZ = 5000
U16_MAX = 65535
LEVELS = 11
PERCENT = 100

POLL_MS = 30
DEBOUNCE_MS = 200


class Gpio:
    def __init__(self, io):
        self._io = io
        self._level = 0

    @classmethod
    def digital_out(cls, pin_id):
        return cls(Pin(pin_id, Pin.OUT, value=0))

    @classmethod
    def pwm_out(cls, pin_id, freq):
        return cls(PWM(Pin(pin_id), freq=freq, duty_u16=0))

    @classmethod
    def input_poll(cls, pin_id):
        return cls(Pin(pin_id, Pin.IN, Pin.PULL_UP))

    @classmethod
    def input_irq(cls, pin_id, handler):
        pin = Pin(pin_id, Pin.IN, Pin.PULL_UP)
        pin.irq(handler=handler, trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING)
        return cls(pin)

    def toggle(self):
        self._io.toggle()

    def step(self):
        self._level = (self._level + 1) % LEVELS
        self._io.duty_u16(self._level * U16_MAX // (LEVELS - 1))
        return self._level

    def value(self):
        return self._io.value()


last_change_ms = 0


def on_irq_button_change(pin):
    global last_change_ms
    now = time.ticks_ms()

    if time.ticks_diff(now, last_change_ms) < DEBOUNCE_MS:
        return

    last_change_ms = now

    if pin.value() == RELEASED:
        return

    level = red.step()
    print("Red:", level * PERCENT // (LEVELS - 1), "%")


led = Gpio.digital_out(LED_PIN)
red = Gpio.pwm_out(RED_PIN, PWM_FREQ_HZ)
poll_button = Gpio.input_poll(POLL_BUTTON_PIN)
irq_button = Gpio.input_irq(IRQ_BUTTON_PIN, on_irq_button_change)

previous = RELEASED

while True:
    current = poll_button.value()

    if current == PRESSED and previous == RELEASED:
        led.toggle()

    previous = current
    time.sleep_ms(POLL_MS)
