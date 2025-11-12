from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_sesion, name='inicio_sesion'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('perfil/', views.perfil_usuario, name='perfil'),
]