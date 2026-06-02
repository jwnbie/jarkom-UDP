import socket
import threading
import sys

# Server Configuration
SERVER_IP = "127.0.0.1"
SERVER_PORT = 9973  # Pastikan angkanya sama dengan server!
BUFFER_SIZE = 1024

# Prompt for the driver's name upon launch
driver_name = input("Enter Driver Name (Lando / Oscar): ").strip()
if not driver_name:
    driver_name = "Driver"

# Initialize UDP Socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def receive_messages():
    """Continuously receive data from the server (Runs on a separate thread)"""
    while True:
        try:
            data, _ = client_socket.recvfrom(BUFFER_SIZE)
            print(data.decode('utf-8'))
        except Exception:
            print("\n[DISCONNECTED] Connection to the server was lost.")
            break

# Start the background receiving thread
receive_thread = threading.Thread(target=receive_messages, daemon=True)
receive_thread.start()

print(f"\n=== Welcome to the McLaren Pit Wall Chatroom ===")
print(f"Logged in as: {driver_name}")
print("Type your message and press Enter. Type 'exit' to quit.\n")

# Send an initial registration signal to the server
init_msg = f"{driver_name} has entered the pit radio channel."
client_socket.sendto(init_msg.encode('utf-8'), (SERVER_IP, SERVER_PORT))

# Main loop for user chat input
try:
    while True:
        message = input()
        if message.lower() == 'exit':
            break
        
        if message.strip():
            # Format the payload with the driver's name tag
            full_message = f"[{driver_name}]: {message}"
            client_socket.sendto(full_message.encode('utf-8'), (SERVER_IP, SERVER_PORT))
except KeyboardInterrupt:
    pass
finally:
    client_socket.close()
    sys.exit()