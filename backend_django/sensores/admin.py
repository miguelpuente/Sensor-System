from django.contrib import admin
from .models import DatoSensor


@admin.register(DatoSensor)
class DatoSensorAdmin(admin.ModelAdmin):
    list_display = ('nombre_sensor', 'tipo_sensor', 'valor', 'unidad', 'timestamp')
