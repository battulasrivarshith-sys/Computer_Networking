
import socket
# Create a UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)
# Bind server to IP address and port number
server_socket.bind(("127.0.0.1", 3536))
print("THE PRESENT UDP Server is ready...")
while True:
    # Receive message from client
    message, client_address = server_socket.recvfrom(1029)
    print("Message from client:", message.decode())
    # Prepare response
    response = "Message received by server"
    # Send response to client
    server_socket.sendto(
        response.encode(),
        client_address
    )
