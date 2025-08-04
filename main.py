import threading
import time
import subprocess
import os
import sys

# Agregamos el path al proyecto django
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend_django'))

from servidor_logs.servidor_logs import LogServer
from sensores_simulados.sensor_temp import SensorTemperatura


# Configura el entorno de Django
def iniciar_django():

    def run():
        subprocess.Popen(["python", "backend_django/manage.py", "runserver"])

    threading.Thread(target=run, daemon=True).start()
    print("[INFO] Servidor Django iniciado.")


# Clase principal del sistema
class SistemaSensores:
    def __init__(self):
        self.log_server = LogServer()
        self.sensor_temp = SensorTemperatura()

    def iniciar_log_server(self):
        threading.Thread(target=self.log_server.start, daemon=True).start()
        print("[INFO] Servidor de logs iniciado.")

    def iniciar_sensores(self):
        threading.Thread(target=self.sensor_temp.ejecutar, daemon=True).start()
        print("[INFO] Sensores iniciados.")

    def ejecutar(self):
        self.iniciar_log_server()
        iniciar_django()
        self.iniciar_sensores()

        print("[INFO] Sistema completo iniciado. Presiona Ctrl+C para salir.")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[INFO] Sistema detenido manualmente.")


if __name__ == "__main__":
    sistema = SistemaSensores()
    sistema.ejecutar()
