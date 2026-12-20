import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

HOST = "127.0.0.1"
PORT = 5000

server.bind((HOST, PORT))

dns_records = {
    "google.com": "142.250.183.14",
    "youtube.com": "142.250.190.14",
    "facebook.com": "157.240.241.35",
    "amazon.com": "205.251.242.103"
}

print("DNS Server is running...")
print("Waiting for client requests...")

while True:
    data, address = server.recvfrom(1024)

    domain = data.decode().lower()

    print("Received domain:", domain)

    ip = dns_records.get(domain, "Domain Not Found")

    server.sendto(ip.encode(), address)