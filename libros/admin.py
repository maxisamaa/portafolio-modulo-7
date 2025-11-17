from django.contrib import admin
from .models import Titulo

@admin.register(Titulo)
class TituloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'autor', 'precio')
    search_fields = ('nombre', 'descripcion', 'autor__nombre')
    list_filter = ('autor',)