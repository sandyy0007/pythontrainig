import socket
import threading

# Define server address
server_host = '127.0.0.1'
server_port = 12345

# Create server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to address
server_socket.bind((server_host, server_port))

# Listen for connections
server_socket.listen(5)

print("Server is waiting for client...")

# Accept client connection
client_socket, client_address = server_socket.accept()

print(f"Connected with client: {client_address}")


# Function to receive messages
def receive_messages():
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                print("\nClient disconnected.")
                break

            print(f"\nClient: {data.decode()}")

        except:
            break


# Start receiving in background
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()

# Send messages
while True:
    message = input("Server: ")

    if message.lower() == "exit":
        client_socket.close()
        server_socket.close()
        break

    client_socket.sendall(message.encode())