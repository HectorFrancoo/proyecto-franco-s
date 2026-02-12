from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Producto, DeudaCliente
from .serializers import ProductoSerializer, DeudaClienteSerializer

# --- VISTA HTML BÁSICA ---
def panel_control(request):
    productos = Producto.objects.all().order_by('stock')
    deudas_pendientes = DeudaCliente.objects.filter(pagado=False)
    total_fiado = deudas_pendientes.aggregate(Sum('monto'))['monto__sum'] or 0
    context = {'inventario': productos, 'deudas': deudas_pendientes, 'total_fiado': total_fiado}
    return render(request, 'core/dashboard.html', context)

# --- VISTA APP MODERNA ---
def vista_api_frontend(request):
    return render(request, 'core/frontend_api.html')

# --- API (LECTURA) ---

@api_view(['GET'])
def api_lista_productos(request):
    productos = Producto.objects.all().order_by('stock')
    serializer = ProductoSerializer(productos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def api_lista_deudas(request):
    deudas = DeudaCliente.objects.filter(pagado=False).order_by('-id')
    serializer = DeudaClienteSerializer(deudas, many=True)
    return Response(serializer.data)

# --- API ACCIONES (VENDER Y COBRAR) ---
# Aquí agregamos los permisos para evitar el error 403 Forbidden

@api_view(['POST'])
@authentication_classes([]) 
@permission_classes([AllowAny])
def api_vender_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if producto.stock > 0:
        producto.stock -= 1
        producto.save()
        return Response({"mensaje": "Venta exitosa", "stock": producto.stock})
    return Response({"error": "Sin stock"}, status=400)

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def api_saldar_deuda(request, id):
    deuda = get_object_or_404(DeudaCliente, id=id)
    deuda.pagado = True
    deuda.save()
    return Response({"mensaje": "Deuda pagada"})