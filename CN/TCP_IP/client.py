import socket

s = socket.socket()
s.connect(('localhost', 12345))

filename = input("Enter filename: ")
s.send(filename.encode())

data = s.recv(4096).decode()
print("File Contents:\n", data)

s.close()