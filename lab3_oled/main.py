"""Lab 3: shows the state of a button on the OLED; another button inverts the colors."""
from machine import Pin, I2C
import time
import ssd1306

# Button whose state is shown, wired to GND
STATE_BUTTON_PIN = 17
# Button that inverts the display colors, wired to GND
INVERT_BUTTON_PIN = 18
# Levels of a button pin with the internal pull-up
PRESSED = 0
RELEASED = 1
# Read period, longer than the contact bounce
POLL_MS = 30

# OLED data and clock pins
OLED_SDA_PIN = 22
OLED_SCL_PIN = 21
# Hardware I2C peripheral 0 (the ESP32 has 0 and 1)
I2C_ID = 0
# Fast mode, the maximum of the SSD1306
I2C_FREQ_HZ = 400000
# Display size in pixels
OLED_WIDTH = 128
OLED_HEIGHT = 64

# Color of a pixel turned off (black, or white when inverted)
PIXEL_OFF = 0
# Top-left corner of each line; the font is 8x8 pixels
TEXT_X = 0
TITLE_Y = 0
STATE_Y = 16
# Text shown for each button level
STATE_TEXT = {
    PRESSED: "PRESSED",
    RELEASED: "RELEASED",
}

# I2C bus and display; the driver sends the init commands and clears it
i2c = I2C(I2C_ID, sda=Pin(OLED_SDA_PIN), scl=Pin(OLED_SCL_PIN), freq=I2C_FREQ_HZ)
oled = ssd1306.SSD1306_I2C(OLED_WIDTH, OLED_HEIGHT, i2c)
# Inputs with internal pull-up: read 1 released, 0 pressed
state_button = Pin(STATE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
invert_button = Pin(INVERT_BUTTON_PIN, Pin.IN, Pin.PULL_UP)


# Draws the title and the state in RAM, then sends the whole image (about 27 ms)
def show_state(level):
    oled.fill(PIXEL_OFF)
    oled.text("Button 17:", TEXT_X, TITLE_Y)
    oled.text(STATE_TEXT[level], TEXT_X, STATE_Y)
    oled.show()


# Level currently on the display; draw it once at start
shown_level = state_button.value()
show_state(shown_level)
# Level of the invert button in the previous read
previous_invert = RELEASED
# 1 when the colors are inverted
inverted = 0

while True:
    level = state_button.value()

    # Redraw only when the state changes
    if level != shown_level:
        show_state(level)
        shown_level = level

    invert_level = invert_button.value()

    # Falling edge of the invert button: one command, no redraw
    if invert_level == PRESSED and previous_invert == RELEASED:
        inverted = 1 - inverted
        oled.invert(inverted)

    previous_invert = invert_level
    time.sleep_ms(POLL_MS)
