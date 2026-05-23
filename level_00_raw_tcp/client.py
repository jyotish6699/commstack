import socket

# create client tcp socket
client = socket.socket()

# client send tcp handshake to server socket address 
client.connect(("127.0.0.1", 5000))

# now, client send message request after tcp connection established into bytes format.
client.send("hello server".encode())
