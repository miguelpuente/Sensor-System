from datetime import datetime
import socket
import json
import os
import django
from django.utils import timezone
import sys

# 1. Agrega 'backend_django' al path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DJANGO_PROJECT_DIR = os.path.join(BASE_DIR, 'backend_django')
sys.path.append(DJANGO_PROJECT_DIR)

# 2. Configura correctamente el módulo de configuración de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_django.settings')

# 3. Setup de Django
django.setup()

from sensores.models import DatoSensor


class LoggerCliente:
    def __init__(self, host="localhost", puerto=9000):
        self.host = host
        self.puerto = puerto

    def enviar_log(self, mensaje_dict):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((self.host, self.puerto))
                s.sendall(json.dumps(mensaje_dict).encode())

            # Guardar en la base de datos
            DatoSensor.objects.create(
                nombre_sensor=mensaje_dict["sensor"],
                tipo_sensor=mensaje_dict["tipo_sensor"],
                valor=float(mensaje_dict["valor"]),
                unidad=mensaje_dict["unidad"],
                timestamp=timezone.make_aware(datetime.fromisoformat(mensaje_dict["timestamp"]))

            )
        except Exception as e:
            print(f"Error al enviar log: {e}")
