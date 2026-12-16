import socket

ESP32_IP = "192.168.4.1"
PORT = 80
BUFFER_SIZE = 1024
TIMEOUT_S = 5
EXIT_COMMAND = "exit"

print("Commands: PWM0..PWM3 <0-255>, ON, OFF, exit")

while True:
    command = input("> ").strip()

    if command == EXIT_COMMAND:
        break
    if command == "":
        continue

    try:
        with socket.create_connection((ESP32_IP, PORT), timeout=TIMEOUT_S) as client:
            client.sendall(command.encode())
            response = client.recv(BUFFER_SIZE).decode()
    except OSError as error:
        print("Connection failed:", error)
        continue

    print(response)
