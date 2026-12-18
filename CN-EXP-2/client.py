import socket

# Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 3445

# Connect to DNS server
client_socket.connect((HOST, PORT))

# Get domain name from user
domain = input("Enter domain name: ")

# Send domain name to server
client_socket.send(domain.encode())

# Receive IP address from server
ip_address = client_socket.recv(1024).decode()

# Display IP address
print("IP Address:", ip_address)

# Close client connection
client_socket.close()

