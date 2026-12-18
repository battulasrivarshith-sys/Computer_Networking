import socket
# Create a UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)
# Get message from user
message = input("Enter message: ")
# Send message to server
client_socket.sendto(
    message.encode(),
    ("127.0.0.1", 3536)
)
# Receive response from server
response, server_address = client_socket.recvfrom(1029)
print("Response from the server:", response.decode())
# Close client socket
client_socket.close()
