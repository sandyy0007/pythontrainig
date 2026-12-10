import socket

# Define server address
server_host = '127.0.0.1'
server_port = 12345

# Create a socket object
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind socket to address
server_socket.bind((server_host, server_port))

# Listen for incoming connections
server_socket.listen(5)

print(f"Server listening on {server_host}:{server_port}")

while True:

    # Accept client connection
    client_socket, client_address = server_socket.accept()

    print(f"Accepted connection from {client_address}")

    # Receive data from client
    data = client_socket.recv(1024)

    print(f"Received data: {data.decode()}")

    # Echo data back to client
    client_socket.sendall(data)

    # Close client connection
    client_socket.close()