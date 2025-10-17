# fila/forms.py

from django import forms
from .models import Espera

class EsperaForm(forms.ModelForm):
    class Meta:
        model = Espera
        # Campos que o usuário irá preencher
        fields = ['nome', 'telefone', 'email', 'quantidade_pessoas']

        # Customiza os rótulos (labels) e tipos de input
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Seu Nome'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(XX) XXXXX-XXXX'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'seu.email@exemplo.com'}),
            'quantidade_pessoas': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Número de pessoas'}),
        }