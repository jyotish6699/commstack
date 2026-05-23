# TCP Networking — Low Level Understanding (Level 00)

# Goal

Understand TCP communication from zero:

- what sockets are
- how client/server communicate
- why sequence matters
- what TCP handshake is
- what accept() returns
- how sockets evolve internally
- how OS manages networking

---

# What Is A Socket?

A socket is:

> an endpoint of communication

Two programs communicate using sockets.

Example:

```text
Client <------ TCP ------> Server
```

---

# Server Code

```python
import socket

server = socket.socket()

server.bind(("127.0.0.1", 5000))

server.listen()

print("Server waiting...")

client_socket, address = server.accept()

print("Connected:", address)

data = client_socket.recv(1024)

print("Message:", data.decode())
```

---

# Client Code

```python
import socket

client = socket.socket()

client.connect(("127.0.0.1", 5000))

client.send("hello server".encode())
```

---

# Server Side Flow

```text
socket()
↓
bind()
↓
listen()
↓
accept()
↓
recv()
```

---

# Client Side Flow

```text
socket()
↓
connect()
↓
send()
```

---

# socket()

Creates communication endpoint.

OS allocates:

- buffers
- TCP structures
- file descriptor
- networking resources

Initial state:

```text
CREATED
```

---

# bind()

Assigns identity/address.

Example:

```text
IP   = 127.0.0.1
PORT = 5000
```

Now OS knows:

```text
traffic for port 5000 belongs here
```

State:

```text
HAS ADDRESS
```

---

# listen()

Converts socket into listening mode.

Purpose:

```text
wait for incoming clients
```

State:

```text
LISTENING
```

---

# accept()

Waits until client connects.

Returns:

```python
client_socket, address
```

---

# client_socket

Connected communication socket.

Purpose:

```text
actual communication
```

---

# address

Contains:

```python
(client_ip, client_port)
```

Example:

```python
('127.0.0.1', 44700)
```

---

# Important

Listening socket:

```text
accepts new clients
```

Connected socket:

```text
communicates with specific client
```

---

# recv()

Receives bytes from connected client.

Example:

```python
data = client_socket.recv(1024)
```

Meaning:

```text
receive maximum 1024 bytes
```

recv() blocks until data arrives.

---

# send()

Sends bytes through socket.

Example:

```python
client.send("hello".encode())
```

---

# Why encode() and decode()

Sockets transmit:

```text
bytes
```

NOT strings.

So:

```python
"hello".encode()
```

becomes:

```python
b'hello'
```

---

# TCP Three-Way Handshake

Purpose:

```text
establish reliable connection
```

---

# Step 1 — SYN

Client says:

```text
"I want communication."
```

Also sends initial sequence number.

---

# Step 2 — SYN-ACK

Server says:

```text
"I received your request.
I also agree."
```

---

# Step 3 — ACK

Client confirms:

```text
"Connection established."
```

---

# Handshake Flow

```text
CLIENT                          SERVER

SYN -------------------------->

      <---------------- SYN-ACK

ACK -------------------------->

CONNECTION ESTABLISHED
```

---

# Important

accept() returns only AFTER successful handshake.

connect() internally triggers handshake.

---

# Why TCP Reliable

TCP provides:

- packet ordering
- retransmission
- duplicate detection
- reliability
- flow control
- congestion control

---

# Socket State Evolution

Server:

```text
CREATED
↓
HAS ADDRESS
↓
LISTENING
↓
CONNECTED
```

Client:

```text
CREATED
↓
CONNECTED
```

---

# Why Sequence Matters

Sockets are state machines.

Every function changes socket state.

Wrong order causes errors.

---

# Example Invalid Sequences

recv() before accept():

```text
No client connected yet
```

accept() before listen():

```text
Socket not in listening mode
```

listen() before socket():

```text
Socket does not exist yet
```

---

# Important Mental Model

Networking is NOT:

```text
magic message transfer
```

Networking is:

```text
state transition systems
```

---

# Underneath Your Python Code

```text
Python
↓
Socket API
↓
OS Kernel
↓
TCP Stack
↓
Network Interface
↓
Packets
```

Most networking logic happens inside:

```text
OS Kernel
```

---

# Key Takeaways

- socket() creates endpoint
- bind() gives address
- listen() waits for clients
- accept() creates connected communication socket
- recv() receives bytes
- send() sends bytes
- encode/decode converts string ↔ bytes
- TCP handshake happens before communication
- SYN starts connection
- ACK confirms communication
- sequence numbers track packets
- sockets are state machines
- sequence/order matters
- OS kernel manages most networking internals
