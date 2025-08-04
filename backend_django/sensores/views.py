# sensores/views.py
from django.views.generic import ListView
from .models import DatoSensor


class DatoSensorListView(ListView):
    model = DatoSensor
    template_name = 'sensores/dashboard.html'
    context_object_name = 'datos'
    ordering = ['-timestamp']
