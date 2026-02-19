from django.http import HttpResponse


# Create your views here.
def vista_ejemplo(request):
    return HttpResponse("Hola Mundo")

def vista_ejemplo2(request):
    return HttpResponse("hola victor")