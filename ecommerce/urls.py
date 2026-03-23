"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from mainapp.views.categoria import *
from mainapp.views.producto import *
from mainapp.views.stock import *
from mainapp.views.usuario import *
from mainapp.views.grupo import *
from mainapp.views.carrito import *
from mainapp.views.pedido import *
from mainapp.views.api import *
from mainapp.views.index import index
from django.contrib.auth.views import LoginView, LogoutView
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path('', index, name='index'),

    path("categoria/crear/", crear_categoria, name='crear_categoria'),
    path("categoria/eliminar/<int:codigo>", eliminar_categoria, name='eliminar_categoria'),
    path("categoria/listar/", listar_categoria, name='listar_categoria'),    
    path("categoria/modificar/<int:codigo>", modificar_categoria, name='modificar_categoria'),    
    
    path("producto/crear/", crear_producto, name='crear_producto'),
    path("producto/eliminar/<int:codigo>", eliminar_producto, name='eliminar_producto'),
    path("producto/listar/", listar_producto, name='listar_producto'),    
    path("producto/modificar/<int:codigo>", modificar_producto, name='modificar_producto'),    
    
    path("stock/crear/", crear_stock, name='crear_stock'),
    path("stock/eliminar/<int:codigo>", eliminar_stock, name='eliminar_stock'),
    path("stock/listar/", listar_stock, name='listar_stock'),    
    path("stock/modificar/<int:codigo>", modificar_stock, name='modificar_stock'),    

    path("usuario/crear/", crear_usuario, name='crear_usuario'),
    path("usuario/eliminar/<int:id>", eliminar_usuario, name='eliminar_usuario'),
    path("usuario/listar/", listar_usuario, name='listar_usuario'),
    path("usuario/modificar/<int:id>", modificar_usuario, name='modificar_usuario'), 

    path("grupo/crear/", crear_grupo, name='crear_grupo'),
    path("grupo/eliminar/<int:id>", eliminar_grupo, name='eliminar_grupo'),
    path("grupo/listar/", listar_grupo, name='listar_grupo'),
    path("grupo/modificar/<int:id>", modificar_grupo, name='modificar_grupo'), 

    path("carrito/agregar/<int:codigo>", carrito_agregar, name='carrito_agregar'),
    path("carrito/quitar/<int:codigo>", carrito_quitar, name='carrito_quitar'),
    path("carrito/eliminar/<int:codigo>", carrito_eliminar, name='carrito_eliminar'),
    path("carrito/listar/", carrito_listar, name='carrito_listar'),

    path("pedido/agregar/", pedido_agregar, name='pedido_agregar'),
    path("pedido/listar/", pedido_listar, name='pedido_listar'),

    path('api/procesapago/', procesa_pago, name='procesa_pago'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)