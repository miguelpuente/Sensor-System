from django.db import models


class DatoSensor(models.Model):
    nombre_sensor = models.CharField(max_length=100)
    tipo_sensor = models.CharField(max_length=50)
    valor = models.FloatField()
    unidad = models.CharField(max_length=20)
    timestamp = models.DateTimeField()

    def __str__(self):
        return f"{self.nombre_sensor} - {self.tipo_sensor} - {self.valor} {self.unidad}"
