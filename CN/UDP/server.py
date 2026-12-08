import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('localhost', 12345))

print("Server waiting for request...")

filename, addr = s.recvfrom(1024)
filename = filename.decode()

try:
    with open(filename, 'r') as f:
        data = f.read()
except FileNotFoundError:
    data = "File not found"

s.sendto(data.encode(), addr)
s.close()