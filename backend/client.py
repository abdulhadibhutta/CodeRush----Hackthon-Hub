import socket

SERVER_HOST = input("Enter server IP address (127.0.0.1 for same computer): ")
PORT = 9000

try:
    # Create TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the server
    client_socket.connect((SERVER_HOST, PORT))

    print("Connected to server successfully!")

    # Receive response from server
    response = client_socket.recv(1024).decode()

    print(f"Connection Type: {response}")

    # Close connection
    client_socket.close()

except ConnectionRefusedError:
    print("Connection failed! Make sure the server is running.")

except OSError as error:
    print(f"Socket error: {error}")
