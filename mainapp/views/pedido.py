import requests
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.forms.models import model_to_dict
from django.utils.timezone import localdate
from ..models import *

# Create your views here.
@login_required(login_url=settings.LOGIN_PAGE)
def pedido_agregar(request):
    if request.method == 'GET':

        url = "http://localhost:8000/api/procesapago/"
        response = requests.post(url)
        resultado = response.json()

        if resultado.get('status') == 'OK':
            pedido = Pedido()
            pedido.cliente = request.user
            pedido.fecha = localdate()
            pedido.save()

            carrito = request.session['carrito']
            for key, prod in carrito.items():
                pedidoDetalle = PedidoDetalle.objects.create(
                    pedido=pedido,
                    producto=Producto.objects.get(codigo=prod['codigo']),
                    precio=prod['precio'],
                    cantidad=prod['cantidad'])

            request.session['carrito'] =  {}
        else:
            print("Pago fallido.")

    return redirect('pedido_listar')

"""
       
       
        """

@login_required(login_url=settings.LOGIN_PAGE)
def pedido_listar(request):
    if request.user.is_superuser:
        pedidos = Pedido.objects.all()
        pedidos_detalle = PedidoDetalle.objects.all()
    else:
        pedidos = Pedido.objects.all().filter(cliente=request.user)
        pedidos_detalle = PedidoDetalle.objects.all()
    return render(request, 'pedido/pedido_list.html', {'pedidos':pedidos, 'pedidos_detalle':pedidos_detalle})

