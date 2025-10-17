# fila/admin.py

from django.contrib import admin
from .models import Espera

# Classe para customizar a exibição no Admin
class EsperaAdmin(admin.ModelAdmin):
    # Campos a serem exibidos na lista (index/changelist)
    list_display = ('nome', 'telefone', 'quantidade_pessoas', 'hora_chegada', 'atendido')

    # Filtros laterais na lista
    list_filter = ('atendido', 'hora_chegada')

    # Campos de busca
    search_fields = ('nome', 'telefone', 'email')

    # Campos que podem ser editados diretamente na lista (cuidado!)
    list_editable = ('atendido',) 

    # Ordem dos campos no formulário de edição/criação (update/add)
    fieldsets = (
        (None, {
            'fields': ('nome', 'telefone', 'email', 'quantidade_pessoas')
        }),
        ('Status da Fila', {
            'fields': ('hora_chegada', 'atendido'),
            'classes': ('collapse',), # Isso colapsa esta seção por padrão
        }),
    )

# Registra o modelo com a customização
admin.site.register(Espera, EsperaAdmin)