from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Biblioteca(models.Model):
    titulo = models.CharField(max_length=30, null=False, blank=False)
    autor = models.CharField(max_length=15, null=False, blank=False)
    ano = models.CharField(max_length=30, null=False, blank=False)
    usuario= models.ForeignKey(User, on_delete=models.CASCADE, default=1)

    def __str__(self):
        return f'Título: {self.titulo}, Autor {self.autor}, Ano de Publicação: {self.ano}'
    
