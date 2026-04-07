from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
# Corregido: Importación directa desde la app
from farnaz.views import subir_imagen 
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Ruta para el formulario de subida
    path('subir/', subir_imagen, name='subir_imagen'),
    # Opcional: Hacer que la página principal sea el formulario
    path('', subir_imagen, name='home'), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)