import socket
import ipaddress

HOST = "0.0.0.0"
PORT = 9000

def get_connection_type(client_ip):
    try:
        client_address = ipaddress.ip_address(client_ip)

        if client_address.is_loopback:
            return "LOCAL"

        return "LOCAL" if client_ip == server_ip else "REMOTE"

    except ValueError:
        return "UNKNOWN"


# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow quick reuse of the port
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Bind server to host and port
server_socket.bind((HOST, PORT))

# Listen for incoming connections
server_socket.listen()

print(f"Socket server is running on port {PORT}...")
print("Waiting for clients...")


try:
    while True:
        client_socket, client_address = server_socket.accept()

        client_ip = client_address[0]
        server_ip = client_socket.getsockname()[0]

        connection_type = get_connection_type(client_ip)

        print(f"\nClient IP: {client_ip}")
        print(f"Client Port: {client_address[1]}")
        print(f"Connection Type: {connection_type}")

        client_socket.sendall(connection_type.encode())

        client_socket.close()

except KeyboardInterrupt:
    print("\nServer shutting down...")

finally:
    server_socket.close()
