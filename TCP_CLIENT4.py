import socket
import os
import json

HOST = '127.0.0.1'
PORT = 5619

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to TCP Server!")

file_name = input("Enter your file name: ")
roll = input("Enter your roll number: ")
filename = input("Enter file name to send: ")

if not os.path.isfile(filename):
    print("File not found!")
    client.close()
    exit()

filesize = os.path.getsize(filename)

details = {
    "name": file_name,
    "roll": roll,
    "filename": os.path.basename(filename),
    "filesize": filesize
}

header = json.dumps(details).encode() + b"\n"
client.sendall(header)

with open(filename, "rb") as file:
    while True:
        data = file.read(4096)
        if not data:
            break
        client.sendall(data)

print("\nFile sent successfully!")

response = client.recv(1024).decode()
print("Server Response:", response)

client.close()