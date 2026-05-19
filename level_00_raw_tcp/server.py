# server.py

import socket

server = socket.socket()

server.bind(("127.0.0.1", 5000))

server.listen()

print("Server waiting...")

client_socket, address = server.accept()

print("Connected:", address)

data = client_socket.recv(1024)

print("Message:", data.decode())
