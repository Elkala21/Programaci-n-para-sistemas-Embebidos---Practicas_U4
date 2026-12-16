import network
import socket
from machine import Pin, PWM

ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid="EASO", password="12121212", authmode=4)
print("Modo AP activado. Conéctate a la red 'EASO'")
print("IP del ESP32:", ap.ifconfig()[0])

pwm_pins = {
    0: PWM(Pin(2), freq=1000),
    1: PWM(Pin(13), freq=1000),
    2: PWM(Pin(12), freq=1000),
    3: PWM(Pin(14), freq=1000),
}

for pwm in pwm_pins.values():
    pwm.duty(0)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('0.0.0.0', 80))
s.listen(1)
print("Servidor TCP listo en IP:", ap.ifconfig()[0])

while True:
    conn, addr = s.accept()
    print("Cliente conectado:", addr)
    request = conn.recv(1024).decode()
    response = "Comando no válido"
    if request.startswith("PWM"):
        try:
            canal = int(request[3])
            parts = request.split()
            valor = int(parts[1])
            valor = max(0, min(255, valor))
            duty = int(valor * 1023 / 255)
            if canal in pwm_pins:
                pwm_pins[canal].duty(duty)
                response = f"PWM{canal} ajustado a {valor}"
            else:
                response = "Canal PWM inválido"
        except Exception as e:
            response = "Error en comando PWM"

    elif "ON" in request:
        Pin(5, Pin.OUT).on()
        response = "LED encendido"
    elif "OFF" in request:
        Pin(5, Pin.OUT).off()
        response = "LED apagado"
    conn.send(response.encode())
    conn.close()
