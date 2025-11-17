from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Editorial

class lista_editoriales(ListView):
    model = Editorial
    template_name = 'lista_editoriales.html'
    context_object_name = 'editoriales'

class crear_editorial(CreateView):
    model = Editorial
    template_name = 'formulario_editorial.html'
    fields = ['nombre']
    success_url = reverse_lazy('lista_editoriales')

class editar_editorial(UpdateView):
    model = Editorial
    template_name = 'formulario_editorial.html'
    fields = ['nombre']
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('lista_editoriales')

class eliminar_editorial(DeleteView):
    model = Editorial
    template_name = 'borrar.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('lista_editoriales')
