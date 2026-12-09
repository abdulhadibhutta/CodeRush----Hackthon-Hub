import socket
import ipaddress

HOST = "0.0.0.0"
PORT = 9000


def get_connection_type(client_ip, server_ip):
    try:
        client_address = ipaddress.ip_address(client_ip)

        if client_address.is_loopback:
            return "LOCAL"

        return "LOCAL" if client_ip == server_ip else "REMOTE"

    except ValueError:
        return "UNKNOWN"


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Socket server is running on {HOST}:{PORT}...")
print("Waiting for clients...")

try:
    while True:
        client_socket, client_address = server_socket.accept()

        with client_socket:
            client_ip = client_address[0]
            server_ip = client_socket.getsockname()[0]

            message = client_socket.recv(1024).decode()

            connection_type = get_connection_type(
                client_ip, server_ip
            )

            print(f"\nClient IP: {client_ip}")
            print(f"Client Port: {client_address[1]}")
            print(f"Message: {message}")
            print(f"Connection Type: {connection_type}")

            client_socket.sendall(connection_type.encode())

except KeyboardInterrupt:
    print("\nServer shutting down...")

finally:
    server_socket.close()
