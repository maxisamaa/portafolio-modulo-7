from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Titulo
from django.shortcuts import render

def index(request):
    return render(request,'index.html')

class lista_titulos(ListView):
    model = Titulo
    template_name = 'lista_titulos.html'
    context_object_name = 'titulos'

class crear_titulo(CreateView):
    model = Titulo
    template_name = 'formulario_titulo.html'
    fields = ['nombre', 'descripcion', 'precio', 'autor']
    success_url = reverse_lazy('lista_titulos')

class editar_titulo(UpdateView):
    model = Titulo
    template_name = 'formulario_titulo.html'
    fields = ['nombre', 'descripcion', 'precio', 'autor']
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('lista_titulos')

class eliminar_titulo(DeleteView):
    model = Titulo
    template_name = 'borrar.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('lista_titulos')
