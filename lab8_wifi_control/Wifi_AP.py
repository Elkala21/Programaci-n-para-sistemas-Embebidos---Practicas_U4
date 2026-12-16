"""Lab 8: ESP32 access point with a TCP server that sets PWMs and an LED (code from the class slide)."""
# Wi-Fi configuration
import network
# TCP/IP communication
import socket
from machine import Pin, PWM

# Access point mode: the ESP32 creates its own network
ap = network.WLAN(network.AP_IF)
ap.active(True)
# authmode=4 is WPA/WPA2-PSK; the password needs at least 8 characters
ap.config(essid="EASO", password="12121212", authmode=4)
print("Modo AP activado. Conéctate a la red 'EASO'")
# ifconfig() returns (ip, netmask, gateway, dns); the AP is always 192.168.4.1
print("IP del ESP32:", ap.ifconfig()[0])

# PWM channel number -> output; pins adapted to the RGB LED (slide: 2, 4, 16, 17)
pwm_pins = {
    0: PWM(Pin(2), freq=1000),
    1: PWM(Pin(13), freq=1000),
    2: PWM(Pin(12), freq=1000),
    3: PWM(Pin(14), freq=1000),
}

# All channels start off; duty() is 0..1023
for pwm in pwm_pins.values():
    pwm.duty(0)

# TCP server: IPv4 (AF_INET) and stream (SOCK_STREAM)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Listen on every interface, port 80
s.bind(('0.0.0.0', 80))
# At most 1 connection waiting to be accepted
s.listen(1)
print("Servidor TCP listo en IP:", ap.ifconfig()[0])

while True:
    # Blocks until a client connects; one command per connection
    conn, addr = s.accept()
    print("Cliente conectado:", addr)
    # Up to 1024 bytes, bytes -> text, e.g. "PWM2 200"
    request = conn.recv(1024).decode()
    response = "Comando no válido"
    # Commands like "PWM0 123"
    if request.startswith("PWM"):
        try:
            # Fourth character is the channel number
            canal = int(request[3])
            # "PWM0 128" -> ["PWM0", "128"]
            parts = request.split()
            valor = int(parts[1])
            # Clamp to 0..255
            valor = max(0, min(255, valor))
            # Scale 0..255 to the 0..1023 of duty()
            duty = int(valor * 1023 / 255)
            if canal in pwm_pins:
                pwm_pins[canal].duty(duty)
                response = f"PWM{canal} ajustado a {valor}"
            else:
                response = "Canal PWM inválido"
        # Bad number, missing value or short command
        except Exception as e:
            response = "Error en comando PWM"

    # Pin 23: LED added for this lab (slide: pin 5)
    elif "ON" in request:
        Pin(23, Pin.OUT).on()
        response = "LED encendido"
    elif "OFF" in request:
        Pin(23, Pin.OUT).off()
        response = "LED apagado"
    # Text -> bytes; then close so the next client can connect
    conn.send(response.encode())
    conn.close()
