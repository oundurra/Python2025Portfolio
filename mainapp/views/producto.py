from django.shortcuts import render, redirect
from django.http import HttpResponse
from ..models import *
from ..forms.producto import ProductoForm

# Create your views here.
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        form.save()
    else:
        form = ProductoForm()

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'producto/producto.html', parameters)

def eliminar_producto(request, codigo):
    producto = Producto.objects.get(codigo = codigo)
    producto.delete()
    return redirect('listar_producto')

def listar_producto(request):
    productos = Producto.objects.all().order_by('codigo')
    return render(request, 'producto/producto_list.html', {'productos':productos})
    
def modificar_producto(request, codigo):
    if request.method == 'POST':
        producto = Producto.objects.get(codigo=codigo)
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        producto = form.save()
        return redirect('listar_producto')
    else:
        producto = Producto.objects.get(codigo = codigo)
        form = ProductoForm(instance=producto)

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'producto/producto.html', parameters)