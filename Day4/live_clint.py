import socket
import threading

# Define server address
server_host = '127.0.0.1'
server_port = 12345

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect((server_host, server_port))

print("Connected to server!")


# Function to receive messages
def receive_messages():
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                print("\nServer disconnected.")
                break

            print(f"\nServer: {data.decode()}")

        except:
            break


# Start receiving in background
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()

# Send messages
while True:
    message = input("Client: ")

    if message.lower() == "exit":
        client_socket.close()
        break

    client_socket.sendall(message.encode())