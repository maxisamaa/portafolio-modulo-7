from django.db import models
from libros.models import Titulo

class Editorial(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    titulos = models.ManyToManyField(Titulo, related_name='editoriales', blank=True)

    def __str__(self):
        return self.nombre