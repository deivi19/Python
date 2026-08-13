from django.contrib import admin
from django.http import HttpResponse
from django.urls import path
from . import views

urlpatterns = [
    path('', lambda request: HttpResponse("<h1>Hola queridos aprendices coderider esta trabajando para que aprendas</h1>")),
    path('code-rider/', lambda request: HttpResponse("Bienvenido a deivi.com")),
    path('bienvenida/', lambda request: HttpResponse("Bienvenido aprendiz, coderider <b>dio respueta</b> desde el archivo <h1>urls.py de la app</h1>")),
    path('despedida/', lambda request: HttpResponse("Gracias por visitarme, coderider despide")),
    path('code-rider/fn_coderider/', views.fn_coderider),
    path('crear-convocatorias/', views.crear_convocatorias),
    path('listar-convocatorias/', views.listar_convocatorias),
    ]