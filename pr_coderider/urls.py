from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.fn_inicio),
    path('', include('app_coderider.urls')),
    path('', include('app_deivi.urls')),
]