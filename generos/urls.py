urlpatterns = [
    # Generos
    path('generos/', views.lista_generos, name='lista_generos'),
    path('generos/nuevo/', views.crear_genero, name='crear_genero'),
    path('generos/editar/<int:id>/', views.editar_genero, name='editar_genero'),
    path('generos/eliminar/<int:id>/', views.eliminar_genero, name='eliminar_genero'),
]