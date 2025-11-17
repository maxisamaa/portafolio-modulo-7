from django.shortcuts import render, redirect

# Create your views here.
def lista_generos(request):
    generos = Genero.objects.all()
    return render(request, 'generos/lista_generos.html', {'generos': generos})

def crear_genero(request):
    if request.method == 'POST':
        form = GeneroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_generos')
    else:
        form = GeneroForm()
    return render(request, 'generos/formulario_genero.html', {'form': form})

def editar_genero(request, id):
    genero = get_object_or_404(Genero, id=id)
    if request.method == 'POST':
        form = GeneroForm(request.POST, instance=genero)
        if form.is_valid():
            form.save()
            return redirect('lista_generos')
    else:
        form = GeneroForm(instance=genero)
    return render(request, 'generos/formulario_genero.html', {'form': form})

def eliminar_genero(request, id):
    genero = get_object_or_404(Genero, id=id)
    if request.method == 'POST':
        genero.delete()
        return redirect('lista_generos')
    return render(request, 'eliminar.html', {'obj': genero})