import socket
import threading
import os

LOG_FILE = os.path.join(os.path.dirname(__file__), '..', 'datos.log')


class LogServer:
    def __init__(self, host='localhost', port=9000):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self):
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen()
        print(f"Servidor de logs escuchando en {self.host}:{self.port}")

        while True:
            client_socket, addr = self.server_socket.accept()
            print(f"Conexión desde {addr}")
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

    def handle_client(self, client_socket):
        with client_socket:
            while True:
                data = client_socket.recv(1024)
                if not data:
                    break
                message = data.decode('utf-8')
                print(f"Log recibido: {message}")
                self.write_log(message)

    def write_log(self, message):
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(message + '\n')


if __name__ == "__main__":
    log_server = LogServer()
    log_server.start()
