from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.forms.models import model_to_dict
from ..models import *

# Create your views here.
@login_required(login_url=settings.LOGIN_PAGE)
def carrito_agregar(request, codigo):
    if request.method == 'GET':
        carrito = request.session['carrito']
        producto = carrito.get(str(codigo))

        if not producto:
            productoModel = Producto.objects.get(codigo=codigo)
            producto = model_to_dict(productoModel, fields=['codigo','nombre','precio','file'])
            if producto.get('file'):
                producto['file'] = productoModel.file.url
            producto.update({'cantidad':1})
        else:
            producto.update({'cantidad':producto.get('cantidad') + 1})
                
        carrito.update({str(codigo):producto})
        request.session['carrito'] = carrito
    return redirect(request.META.get('HTTP_REFERER'))

@login_required(login_url=settings.LOGIN_PAGE)
def carrito_quitar(request, codigo):
    if request.method == 'GET':
        carrito = request.session['carrito']
        producto = carrito.get(str(codigo))

        if producto.get('cantidad') > 1:
            producto.update({'cantidad':producto.get('cantidad') - 1})
            carrito.update({str(codigo):producto})
            request.session['carrito'] = carrito
    
    return redirect(request.META.get('HTTP_REFERER'))

@login_required(login_url=settings.LOGIN_PAGE)
def carrito_eliminar(request, codigo):
    if request.method == 'GET':
        carrito = request.session['carrito']
        del carrito[str(codigo)]
        request.session['carrito'] = carrito

    return redirect(request.META.get('HTTP_REFERER'))

@login_required(login_url=settings.LOGIN_PAGE)
def carrito_listar(request):
    carrito = request.session['carrito']
    return render(request, 'carrito/carrito_list.html', {'carrito':carrito})

