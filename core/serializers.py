from rest_framework import serializers
from .models import Producto, DeudaCliente

class ProductoSerializer(serializers.ModelSerializer):
    # Lógica Extrapolada:
    # Agregamos un campo "extra" que no está en la BD, sino calculado
    # para que el frontend sepa si pintar la alerta roja o no.
    alerta_stock = serializers.ReadOnlyField(source='tiene_stock_bajo')
    categoria_nombre = serializers.CharField(source='get_categoria_display', read_only=True)

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'categoria', 'categoria_nombre', 'precio', 'stock', 'alerta_stock']

class DeudaClienteSerializer(serializers.ModelSerializer):
    # Formateamos la fecha para que se lea mejor (dd/mm/aaaa)
    fecha_formato = serializers.DateField(source='fecha', format="%d/%m/%Y", read_only=True)

    class Meta:
        model = DeudaCliente
        fields = ['id', 'cliente', 'concepto', 'monto', 'fecha_formato', 'pagado']