
import socket
import os

os.makedirs("output", exist_ok=True)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 5619)

message = input("Enter a message: ")

client_socket.sendto(message.encode(), server_address)

print("Message sent to server:", message)

response, server = client_socket.recvfrom(1024)

print("Server response:", response.decode())

with open("output/client_output.txt", "w") as file:
    file.write("UDP CLIENT OUTPUT\n")
    file.write("Message sent: " + message + "\n")
    file.write("Server response: " + response.decode() + "\n")

client_socket.close()