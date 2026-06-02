import socket

# Server Configuration
SERVER_IP = "127.0.0.1"  # Localhost for local testing
SERVER_PORT = 9973       # Port adjusted to avoid conflicts (matching whiteboard)
BUFFER_SIZE = 1024

# Initialize UDP Socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((SERVER_IP, SERVER_PORT))

# Set to store active client addresses (IP, Port)
clients = set()

print(f"[SERVER RUNNING] Listening for data on {SERVER_IP}:{SERVER_PORT} via UDP...")

while True:
    try:
        data, client_address = server_socket.recvfrom(BUFFER_SIZE)
        message = data.decode('utf-8')
        
        # If a new client sends a message for the first time, register them
        if client_address not in clients:
            clients.add(client_address)
            
            # Format according to the whiteboard: IP#Port > joined
            join_msg = f"{client_address[0]}#{client_address[1]} > joined"
            print(f"[NEW CONNECTION] {join_msg}")
            
            # Broadcast the join notification to all other clients
            for client in clients:
                if client != client_address:
                    server_socket.sendto(join_msg.encode('utf-8'), client)

        # Relay normal chat messages
        if message and "entered the pit radio channel" not in message:
            print(f"[{client_address[0]}:{client_address[1]}]: {message}")
            
            # Prepend connection info to match the whiteboard diagram rules
            formatted_message = f"{client_address[0]}#{client_address[1]} > {message}"
            
            # Broadcast the message to all clients EXCEPT the sender
            for client in clients:
                if client != client_address:
                    server_socket.sendto(formatted_message.encode('utf-8'), client)
                    
    except Exception as e:
        print(f"[ERROR] An error occurred: {e}")
        break

server_socket.close()