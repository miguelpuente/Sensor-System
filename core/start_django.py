import os
import sys

# Agregar 'backend_django' al sys.path para que 'proyecto_django' sea importable
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_PATH = os.path.join(BASE_DIR, "backend_django")
sys.path.append(BACKEND_PATH)


def iniciar_django():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "proyecto_django.settings")

    import django
    django.setup()
