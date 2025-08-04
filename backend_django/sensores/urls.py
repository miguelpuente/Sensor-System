from django.urls import path
from .views import DatoSensorListView


urlpatterns = [
    path('dashboard/', DatoSensorListView.as_view(), name='dashboard'),
]
