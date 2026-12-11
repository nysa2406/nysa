import socket
import threading


def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
        except OSError:
            break
        if not data:
            print("\nServer disconnected.")
            break
        message = data.decode(errors="replace")
        if message.strip().lower() == 'exit':
            print("\nServer disconnected.")
            break
        print(f"\nFrom server: {message}")


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect(('127.0.0.1', 5000))
        print("Connected to server. Type 'exit' to quit.")

        threading.Thread(target=receive, args=(client_socket,), daemon=True).start()

        while True:
            try:
                message = input()
            except EOFError:
                break
            client_socket.sendall(message.encode())
            if message.lower() == 'exit':
                break


if __name__ == '__main__':
    start_client()