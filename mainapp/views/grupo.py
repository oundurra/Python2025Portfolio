from django.shortcuts import render, redirect
from ..forms.grupo import GrupoForm
from django.contrib.auth.models import Group

def crear_grupo(request):
    if request.method == 'POST':
        form = GrupoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_grupo') # Redirect to a login page or success page
    else:
        form = GrupoForm()
    return render(request, 'grupo/grupo.html', {'form': form})

def listar_grupo(request):
    grupos = Group.objects.all()
    return render(request, 'grupo/grupo_list.html', {'grupos':grupos})

def eliminar_grupo(request, id):
    grupo = Group.objects.get(id = id)
    grupo.delete()
    return redirect('grupo/grupo_list.html')

def modificar_grupo(request, id):
    if request.method == 'POST':
        grupo = Group.objects.get(id=id)
        grupo.name = request.POST['name']
        grupo.save()
        return redirect('listar_grupo')
    else:
        grupo = Group.objects.get(id=id)
        form = GrupoForm(instance=grupo)

    parameters = {
        'form':form,
        'edit':True
    }

    return render(request, 'grupo/grupo.html', parameters)