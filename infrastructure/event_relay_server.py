import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen(2)

print("[COMMSTACK RUNNING]")

producer_socket, producer_address = server.accept()

print(f"[PRODUCER CONNECTED] {producer_address}")

consumer_socket, consumer_address = server.accept()

print(f"[CONSUMER CONNECTED] {consumer_address}")

while True:
    data = producer_socket.recv(1024)

    if not data:
        print("[PRODUCER DISCONNECTED]")
        break

    decoded = data.decode()

    print(f"[EVENT RECEIVED] {decoded}")

    consumer_socket.send(data)