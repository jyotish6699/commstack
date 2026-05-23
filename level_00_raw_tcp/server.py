import socket

# create server socket for listening 
server = socket.socket()

# bind address of server to socket so that client can send tcp handshake request to this address
server.bind(("127.0.0.1", 5000))

# now, server can listen tcp handshake request
server.listen()

print("Server waiting...")

# now, server will accept tcp handshake with client socket and client_socket is established for communication with client address
# accept method returns a tuple of two value one is client socket and 2nd is address of socket of client
client_socket, address = server.accept()

print("Connected:", address)

# now, data is recv from client side through client socket in 1024 bytes of data
data = client_socket.recv(1024)

# now, bytes data is decode in string format 
print("Message:", data.decode())
