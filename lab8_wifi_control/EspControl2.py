"""Lab 8: PC client that sends commands to the ESP32 over its Wi-Fi network."""
import socket

# Fixed IP of the ESP32 in access point mode
ESP32_IP = "192.168.4.1"
PORT = 80
# Largest response read at once
BUFFER_SIZE = 1024
# Seconds to wait before giving up on the ESP32
TIMEOUT_S = 5
EXIT_COMMAND = "exit"

print("Commands: PWM0..PWM3 <0-255>, ON, OFF, exit")

while True:
    command = input("> ").strip()

    if command == EXIT_COMMAND:
        break
    if command == "":
        continue

    # New connection per command: the server closes it after each response
    try:
        # with closes the socket when the block ends
        with socket.create_connection((ESP32_IP, PORT), timeout=TIMEOUT_S) as client:
            client.sendall(command.encode())
            response = client.recv(BUFFER_SIZE).decode()
    # Not connected to "EASO", server not running, or timeout
    except OSError as error:
        print("Connection failed:", error)
        continue

    print(response)
