from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def invetory(request):
  return render(request, 'invetory/invetory.html')