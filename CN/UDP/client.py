import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

filename = input("Enter filename: ")
s.sendto(filename.encode(), ('localhost', 12345))

data, addr = s.recvfrom(4096)

print("File Contents:\n", data.decode())

s.close()