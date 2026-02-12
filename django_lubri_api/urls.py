from django.contrib import admin
from django.urls import path
from core.views import (
    panel_control, 
    vista_api_frontend, 
    api_lista_productos, 
    api_lista_deudas, 
    api_vender_producto, 
    api_saldar_deuda
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Vista Antigua
    path('', vista_api_frontend, name='home'),
    
    # VISTA NUEVA (FRANCO'S)
    path('app-moderna/', vista_api_frontend, name='app_moderna'),

    # APIs (Conexiones internas)
    path('api/inventario/', api_lista_productos),
    path('api/deudas/', api_lista_deudas),
    path('api/vender/<int:id>/', api_vender_producto),
    path('api/cobrar/<int:id>/', api_saldar_deuda),
]