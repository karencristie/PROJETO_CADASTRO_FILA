# fila/views.py

from django.shortcuts import render, redirect
from .forms import EsperaForm

def cadastro_espera(request):
    if request.method == 'POST':
        # Se a requisição for POST, preenche o formulário com os dados enviados
        form = EsperaForm(request.POST)
        if form.is_valid():
            # Salva o novo registro no banco de dados
            form.save()
            # Redireciona para uma página de sucesso (pode ser a mesma ou outra)
            return redirect('sucesso_cadastro')
    else:
        # Se for GET, cria um formulário vazio
        form = EsperaForm()

    return render(request, 'fila/cadastro.html', {'form': form})

def sucesso_cadastro(request):
    return render(request, 'fila/sucesso.html')