from functools import wraps
from logger import LoggerCliente


def loggear(origen="Funcion"):
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger = LoggerCliente()
            logger.enviar_log(origen, f"Llamada a función '{func.__name__}'")
            resultado = func(*args, **kwargs)
            return resultado
        return wrapper
    return decorador
