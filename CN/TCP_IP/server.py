import socket

s = socket.socket()
s.bind(('localhost', 12345))
s.listen(1)

print("Server waiting for connection...")
conn, addr = s.accept()
print("Client connected")

filename = conn.recv(1024).decode()

try:
    with open(filename, 'r') as f:
        data = f.read()
    conn.send(data.encode())
except FileNotFoundError:
    conn.send("File not found".encode())

conn.close()
s.close()