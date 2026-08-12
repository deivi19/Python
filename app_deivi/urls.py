from django.contrib import admin
from django.http import HttpResponse
from django.urls import path
from . import views

urlpatterns = [
    path('code-rider/fn_deivi/', views.fnDeivi),
]