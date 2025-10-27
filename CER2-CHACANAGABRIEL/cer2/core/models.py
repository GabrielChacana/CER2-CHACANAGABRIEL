from django.db import models

from django.contrib.auth.models import User

# Create your models here.

class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    
    
    imagen_nombre = models.CharField(
        max_length=100, 
        blank=True, 
        help_text="En este campo se debe colocar el nombre de la imagen que se quiere colocar (Quimica.jpg) (la imagen debe estar en 'core/static/core/images/')"
    )
    
    fecha = models.DateTimeField()
    lugar = models.CharField(max_length=150)
    plazas_disponibles = models.PositiveIntegerField(default=50) 
    asistentes = models.ManyToManyField(User, related_name='eventos_asistidos', blank=True)

    def __str__(self):
        return self.titulo