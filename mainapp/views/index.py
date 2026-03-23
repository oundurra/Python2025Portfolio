from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.conf import settings
from ..models import Producto

login_url = '/login/'

# Create your views here.
@login_required(login_url=settings.LOGIN_PAGE)
def index(request):
    if not 'carrito' in request.session:
        request.session['carrito'] =  {}

    productos = Producto.objects.all()
    return render(request, 'index.html', {'productos':productos})

