import socket
import os
import json

HOST = '127.0.0.1'
PORT = 5619

os.makedirs("received_files", exist_ok=True)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("TCP Server is running...")
print("Waiting for client connection...")

client_socket, address = server.accept()
print("Connected to:", address)

# Receive header
header = b""
while not header.endswith(b"\n"):
    part = client_socket.recv(1)
    if not part:
        raise ConnectionError("Client disconnected")
    header += part

details = json.loads(header.decode())
file_name = os.path.basename(details["filename"])
file_size = details["filesize"]

print("\nStudent Details:")
print(" File Name:", details["filename"])
print("Roll Number:", details["roll"])

# Receive file
received_data = b""

while len(received_data) < file_size:
    chunk = client_socket.recv(min(4096, file_size - len(received_data)))
    if not chunk:
        raise ConnectionError("File transfer interrupted")
    received_data += chunk

file_path = os.path.join("received_files", file_name)

with open(file_path, "wb") as file:
    file.write(received_data)

print("\nFile received successfully!")
print("Saved at:", file_path)

client_socket.sendall(b"File received successfully!")

client_socket.close()
server.close()