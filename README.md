# Sensor System

Sistema de monitoreo de sensores con arquitectura modular utilizando Python y Django. Este proyecto permite simular sensores, recibir sus datos mediante sockets, almacenarlos en una base de datos con Django y registrar logs en un archivo.

---

## 📁 Estructura del Proyecto

```
sensor_system/
├── backend_django/
│   └── proyecto_django/        ← Proyecto Django
│       └── sensores/           ← App "sensores"
├── core/
│   ├── logger.py               ← Cliente logger (cliente_socket)
│   ├── observador.py           ← Observador con POO
│   ├── decoradores.py          ← Decoradores para logging
│   └── start_django.py         ← Módulo para iniciar Django desde script
├── servidor_logs/
│   └── servidor_logs.py        ← Servidor de logs central
├── sensores_simulados/
│   └── sensor_temp.py          ← Cliente sensor simulado
├── datos.log                   ← Archivo donde se escriben los logs
├── main.py                     ← Inicia el sistema completo
└── README.md                   ← Este archivo
```

---

## 🚀 Cómo ejecutar el proyecto

### 1. Crear entorno virtual e instalar dependencias

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configurar Django

```bash
cd backend_django/
python manage.py migrate
python manage.py createsuperuser  # Opcional, para panel de admin
```

### 3. Ejecutar el sistema completo

```bash
python main.py
```

Este script realiza lo siguiente:
- Inicia el servidor de logs (`servidor_logs.py`)
- Lanza Django embebido (`start_django.py`)
- Activa el observador que simula sensores (`observador.py`)

---

## 📡 Comunicación entre componentes

- `sensor_temp.py` simula un sensor real y envía datos vía socket.
- `servidor_logs.py` escucha los datos, los registra en `datos.log` y los guarda en la base de datos mediante los modelos de Django (`DatoSensor`).
- El modelo `DatoSensor` permite almacenar: `sensor`, `tipo_sensor`, `valor`, `unidad`, `timestamp`.
- Los decoradores del módulo `decoradores.py` se usan para loguear métodos del observador.

---

## 🧪 Simulación de sensores

Ejemplo de mensaje enviado:

```json
{
  "sensor": "Sen152",
  "tipo_sensor": "temperatura",
  "valor": 25.94,
  "unidad": "C°",
  "timestamp": "2025-08-04T15:15:38.082025"
}
```

---

## 📍 Rutas de los servidores
Dashboard Django (panel administrativo y vista de sensores)
http://localhost:8000/dashboard/

---

## 📋 Requisitos

- Python 3.9+
- Django 5+

---

## 📌 Notas adicionales

- El proyecto usa sockets TCP para la comunicación.
- Soporte para múltiples sensores simultáneos.
- Se recomienda ejecutar `main.py` para inicializar todo el sistema.

---

## 🧑‍💻 Autor

Miguel Puente

---