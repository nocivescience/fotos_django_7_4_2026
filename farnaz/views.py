from django.shortcuts import render, redirect
from .forms import ImagenForm
from .models import Imagen # Importamos el modelo

def subir_imagen(request):
    if request.method == 'POST':
        form = ImagenForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('subir_imagen')
    else:
        form = ImagenForm()
    
    # BUSCAMOS TODAS LAS IMÁGENES:
    # Esto hace un "SELECT * FROM farnaz_imagen" en MariaDB
    imagenes = Imagen.objects.all().order_by('-subido_el')
    
    return render(request, 'farnaz/subir.html', {
        'form': form,
        'imagenes': imagenes  # Enviamos la lista al HTML
    })