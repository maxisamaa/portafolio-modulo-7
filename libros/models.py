from django.db import models
from autores.models import Autor

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    sinopsis = models.TextField()
    detalles = models.OneToOneField(DetalleLibro, on_delete=models.CASCADE)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    editorial = models.ForeignKey(Editorial, on_delete=models.CASCADE)
    generos = models.ManyToManyField(Genero, blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.titulo