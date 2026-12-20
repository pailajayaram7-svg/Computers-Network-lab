import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

HOST = "127.0.0.1"
PORT = 5000

domain = input("Enter domain name: ")

client.sendto(domain.encode(), (HOST, PORT))

data, address = client.recvfrom(1024)

print("Domain Name:", domain)
print("IP Address:", data.decode())

client.close()