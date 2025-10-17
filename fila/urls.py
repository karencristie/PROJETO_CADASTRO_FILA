# fila/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.cadastro_espera, name='cadastro'),
    path('sucesso/', views.sucesso_cadastro, name='sucesso_cadastro'),
]