from django.shortcuts import render
from django.http import HttpResponse
from . import forms

# Create your views here.
def invetory(request):
  return render(request, 'invetory/invetory.html')

def stock_movement(request):
  form = forms.StockMovementForm()
  return render(request, 'invetory/stockmovement.html', {'form': form})
