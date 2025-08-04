import sys
import os
import json
from datetime import datetime
# sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import random
import time
from core.observador import Observable
from core.logger import LoggerCliente


class SensorTemperatura(Observable):
    def __init__(self):
        super().__init__()
        self.logger = LoggerCliente()

    def leer_temperatura(self):
        return round(random.uniform(0, 39), 2)

    def ejecutar(self):
        while True:
            valor = self.leer_temperatura()
            timestamp_actual = datetime.now().isoformat()
            mensaje_dict = {
                "sensor": "Sen152",
                "tipo_sensor": "temperatura",
                "valor": valor,
                "unidad": "C°",
                "timestamp": timestamp_actual
            }

            self.logger.enviar_log(mensaje_dict)
            self.notificar_observadores(valor)

            time.sleep(5)
