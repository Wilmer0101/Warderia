from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def login_view(request):
    return render(request, "login.html")


def principal_view(request):
    return render(request, "principal.html")


from django.shortcuts import render

def formulario_view(request):
    return render(request, "formulario.html")

def informacion_view(request):
    return render(request, "informacion.html")

def cliente_view(request):
    return render(request, "cliente.html")
