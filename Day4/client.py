import socket

# Define server address
server_host = '127.0.0.1'
server_port = 12345

# Create a socket object
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect((server_host, server_port))

print(f"Connected to server on {server_host}:{server_port}")

# Send message to server
message = "Hello, Server!"

client_socket.sendall(message.encode())

# Receive response from server
data = client_socket.recv(1024)

print(f"Received from server: {data.decode()}")

# Close client connection
client_socket.close()