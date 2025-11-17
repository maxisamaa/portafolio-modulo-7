from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'), # la vista index viene en el *
    path('titulos/', lista_titulos.as_view(), name='lista_titulos'),
    path('titulos/crear/', crear_titulo.as_view(), name='crear_titulo'),
    path('titulos/editar/<int:pk>/', editar_titulo.as_view(), name='editar_titulo'),
    path('titulos/eliminar/<int:pk>/', eliminar_titulo.as_view(), name='eliminar_titulo'),
]
