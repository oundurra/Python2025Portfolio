from django.shortcuts import render, redirect
from django.http import HttpResponse
from ..models import *
from ..forms.stock import StockForm

# Create your views here.
def crear_stock(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        form.save()
    else:
        form = StockForm()

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'stock/stock.html', parameters)

def eliminar_stock(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    stock = producto.stock
    stock.delete()
    return redirect('listar_stock')

def listar_stock(request):
    stocks = Stock.objects.all()
    return render(request, 'stock/stock_list.html', {'stocks':stocks})
    
def modificar_stock(request, codigo):
    if request.method == 'POST':
        stock = Stock.objects.get(producto=codigo)
        form = StockForm(request.POST, instance=stock)
        stock = form.save()
        return redirect('listar_stock')
    else:
        stock = Stock.objects.get(producto=codigo)
        form = StockForm(instance=stock)

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'stock/stock.html', parameters)