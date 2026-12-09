import socket

SERVER_HOST = input("Enter server IP address: ")
PORT = 9000

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_socket.connect((SERVER_HOST, PORT))

    print("Connected to server successfully!")

    message = "Hello from CodeRush client"
    client_socket.sendall(message.encode())

    response = client_socket.recv(1024).decode()

    print(f"Server Response: {response}")

    client_socket.close()

except ConnectionRefusedError:
    print("Connection failed! Make sure the server is running.")

except OSError as error:
    print(f"Socket error: {error}")
