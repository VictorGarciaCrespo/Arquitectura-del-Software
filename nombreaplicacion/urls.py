
from django.urls import path
from . import views

urlpatterns = [
    path('ejemplo/', views.vista_ejemplo, name='HolaMundo'),
    path('ejemplo2/', views.vista_ejemplo2, name='hola victor')
]