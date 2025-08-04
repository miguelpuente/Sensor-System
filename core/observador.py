from abc import ABC, abstractmethod


class Observador(ABC):
    @abstractmethod
    def actualizar(self, dato):
        pass


class Observable:
    def __init__(self):
        self._observadores = []

    def agregar_observador(self, observador: Observador):
        self._observadores.append(observador)

    def remover_observador(self, observador: Observador):
        self._observadores.remove(observador)

    def notificar_observadores(self, dato):
        for observador in self._observadores:
            observador.actualizar(dato)
