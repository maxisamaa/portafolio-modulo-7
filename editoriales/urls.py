from django.urls import path
from .views import *

urlpatterns = [
    path('editoriales/', lista_editoriales.as_view(), name='lista_editoriales'),
    path('editoriales/crear/', crear_editorial.as_view(), name='crear_editorial'),
    path('editoriales/editar/<int:pk>/', editar_editorial.as_view(), name='editar_editorial'),
    path('editoriales/eliminar/<int:pk>/', eliminar_editorial.as_view(), name='eliminar_editorial'),
]
