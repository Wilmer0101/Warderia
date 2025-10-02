from django.urls import path
from .views import login_view, principal_view, formulario_view, informacion_view, cliente_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('principal/', principal_view, name='principal'), 
    path('formulario/', formulario_view, name='formulario'),   # nueva
    path('informacion/', informacion_view, name='informacion'), # nueva
    path('cliente/', cliente_view, name='cliente'),
]



