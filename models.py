from django.db import models
from django.contrib.auth.models import User

class Producto(models.Model):
    CATEGORIAS = [
        ('iluminacion', 'Iluminación'),
        ('textiles', 'Textiles'),
        ('decoracion', 'Decoración'),
        ('organizadores', 'Organizadores'),
    ]
    
    nombre = models.CharField(max_length=150)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    subtitulo = models.CharField(max_length=100, help_text="Ej. Cerámica · Lino")
    descripcion = models.TextField(help_text="Descripción detallada del producto")
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen_url = models.URLField(max_length=500, help_text="URL de la imagen o ruta estática")
    destacado = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

class Pedido(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    fecha = models.DateTimeField(auto_now_add=True)
    completado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.usuario.username} - {self.producto.nombre}"