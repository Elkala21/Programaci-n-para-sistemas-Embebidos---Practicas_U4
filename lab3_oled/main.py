from machine import Pin, I2C
import time
import ssd1306

STATE_BUTTON_PIN = 17
INVERT_BUTTON_PIN = 18
PRESSED = 0
RELEASED = 1
POLL_MS = 30

OLED_SDA_PIN = 22
OLED_SCL_PIN = 21
I2C_ID = 0
I2C_FREQ_HZ = 400000
OLED_WIDTH = 128
OLED_HEIGHT = 64

PIXEL_OFF = 0
TEXT_X = 0
TITLE_Y = 0
STATE_Y = 16
STATE_TEXT = {
    PRESSED: "PRESSED",
    RELEASED: "RELEASED",
}

i2c = I2C(I2C_ID, sda=Pin(OLED_SDA_PIN), scl=Pin(OLED_SCL_PIN), freq=I2C_FREQ_HZ)
oled = ssd1306.SSD1306_I2C(OLED_WIDTH, OLED_HEIGHT, i2c)
state_button = Pin(STATE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
invert_button = Pin(INVERT_BUTTON_PIN, Pin.IN, Pin.PULL_UP)


def show_state(level):
    oled.fill(PIXEL_OFF)
    oled.text("Button 17:", TEXT_X, TITLE_Y)
    oled.text(STATE_TEXT[level], TEXT_X, STATE_Y)
    oled.show()


shown_level = state_button.value()
show_state(shown_level)
previous_invert = RELEASED
inverted = 0

while True:
    level = state_button.value()

    if level != shown_level:
        show_state(level)
        shown_level = level

    invert_level = invert_button.value()

    if invert_level == PRESSED and previous_invert == RELEASED:
        inverted = 1 - inverted
        oled.invert(inverted)

    previous_invert = invert_level
    time.sleep_ms(POLL_MS)
