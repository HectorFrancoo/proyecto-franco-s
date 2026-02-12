from django.db import models

# Create your models here.
from django.db import models

class Producto(models.Model):
    CATEGORIAS = [
        ('motor', 'Aceite de Motor'),
        ('transmision', 'Aceite de Transmisión'),
        ('filtro', 'Filtros'),
        ('repuesto', 'Repuestos Varios'),
    ]

    nombre = models.CharField(max_length=100, help_text="Ej: Castrol GTX 20W50")
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0, help_text="Cantidad actual en almacén")
    stock_minimo = models.IntegerField(default=10, help_text="Alerta cuando baje de este número")

    def __str__(self):
        return f"{self.nombre} ({self.stock} unid.)"

    # Lógica de Negocio: Método para saber si falta mercadería
    def tiene_stock_bajo(self):
        return self.stock <= self.stock_minimo

class DeudaCliente(models.Model):
    cliente = models.CharField(max_length=100, help_text="Nombre del cliente o taller")
    concepto = models.CharField(max_length=200, help_text="Ej: Fiado 1 galón Shell Helix")
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField(auto_now_add=True)
    pagado = models.BooleanField(default=False)

    def __str__(self):
        estado = "PAGADO" if self.pagado else "DEBE"
        return f"{self.cliente} - ${self.monto} [{estado}]"