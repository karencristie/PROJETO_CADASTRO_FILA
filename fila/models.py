# fila/models.py

from django.db import models
from django.utils import timezone

class Espera(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(max_length=100, blank=True, null=True)
    quantidade_pessoas = models.IntegerField()
    hora_chegada = models.DateTimeField(default=timezone.now)
    atendido = models.BooleanField(default=False)

    class Meta:
        ordering = ['hora_chegada'] # Ordena a fila pelo horário de chegada
        verbose_name = "Registro de Espera"
        verbose_name_plural = "Registros de Espera"

    def __str__(self):
        return f"{self.nome} ({self.quantidade_pessoas} pessoas) - Chegada: {self.hora_chegada.strftime('%H:%M')}"