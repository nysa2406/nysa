import socket
import threading


def receive(conn):
    while True:
        try:
            data = conn.recv(1024)
        except OSError:
            break
        if not data:
            print("\nClient disconnected.")
            break
        message = data.decode(errors="replace")
        if message.strip().lower() == 'exit':
            print("\nClient disconnected.")
            break
        print(f"\nFrom client: {message}")


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(('127.0.0.1', 5000))
        server_socket.listen(1)

        print("Server listening on 127.0.0.1:5000...")
        conn, address = server_socket.accept()
        with conn:
            print(f"Connected to: {address}")

            threading.Thread(target=receive, args=(conn,), daemon=True).start()

            while True:
                try:
                    message = input()
                except EOFError:
                    break
                conn.sendall(message.encode())
                if message.lower() == 'exit':
                    break


if __name__ == '__main__':
    start_server()