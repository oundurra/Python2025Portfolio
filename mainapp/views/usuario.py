from django.shortcuts import render, redirect
from django.http import HttpResponse
from ..forms.usuario import CreateUserForm, UpdateUserForm
from django.contrib.auth import get_user_model

def crear_usuario(request):
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Redirect to a login page or success page
    else:
        form = CreateUserForm()
    return render(request, 'usuario/usuario.html', {'form': form})

def listar_usuario(request):
    usuarios = get_user_model().objects.all()
    return render(request, 'usuario/usuario_list.html', {'usuarios':usuarios})

def eliminar_usuario(request, id):
    usuario = get_user_model().objects.get(id = id)
    usuario.delete()
    return redirect('usuario/usuario_list.html')

def modificar_usuario(request, id):
    if request.method == 'POST':
        usuario = get_user_model().objects.get(id=id)
        usuario.username = request.POST['username']
        usuario.first_name = request.POST['first_name']
        usuario.last_name = request.POST['last_name']
        usuario.email = request.POST['email']
        usuario.set_password(request.POST['pwd'])
        usuario.groups.add(request.POST['group'])
        usuario.save()
        
        return redirect('listar_usuario')
    else:
        usuario = get_user_model().objects.get(id = id)
        form = UpdateUserForm(instance=usuario)

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'usuario/usuario.html', parameters)