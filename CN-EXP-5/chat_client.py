import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 12345))

print("Connected to Chat Server")

while True:
    msg = input("Client: ")

    client.sendall(msg.encode())

    if msg.lower() == "exit":
        break

    reply = client.recv(1024).decode()

    if not reply:
        break

    print("Server:", reply)

    if reply.lower() == "exit":
        break

client.close()

print("Disconnected from Server.")
