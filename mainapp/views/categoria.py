from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from ..models import *
from ..forms.categoria import CategoriaForm

# Create your views here.
@login_required(login_url=settings.LOGIN_PAGE)
def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        form.save()
    else:
        form = CategoriaForm()

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'categoria/categoria.html', parameters)

@login_required(login_url=settings.LOGIN_PAGE)
def eliminar_categoria(request, codigo):
    categoria = Categoria.objects.get(codigo = codigo)
    categoria.delete()
    return redirect('listar_categoria')

@login_required(login_url=settings.LOGIN_PAGE)
def listar_categoria(request):
    categorias = Categoria.objects.all()
    return render(request, 'categoria/categoria_list.html', {'categorias':categorias})

@login_required(login_url=settings.LOGIN_PAGE)
def modificar_categoria(request, codigo):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        form.save()
    else:
        categoria = Categoria.objects.get(codigo = codigo)
        form = CategoriaForm(instance=categoria)

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'categoria/categoria.html', parameters)