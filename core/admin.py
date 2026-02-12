from django.contrib import admin
from .models import Producto, DeudaCliente

# Esto permite gestionar tu negocio desde /admin
admin.site.register(Producto)
admin.site.register(DeudaCliente)