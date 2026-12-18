import socket
import os

os.makedirs("output", exist_ok=True)

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 5619)
server_socket.bind(server_address)

print("UDP Server is running...")
print("Waiting for client message...")

message, client_address = server_socket.recvfrom(1024)

received_message = message.decode()

print("Client address:", client_address)
print("Received message:", received_message)

response = "Message received successfully!"
server_socket.sendto(response.encode(), client_address)

print("Response sent:", response)

with open("output/server_output.txt", "w") as file:
    file.write("UDP SERVER OUTPUT\n")
    file.write("UDP Server is running...\n")
    file.write("Waiting for client message...\n")
    file.write("Received message: " + received_message + "\n")
    file.write("Response sent: " + response + "\n")

server_socket.close()