from django.shortcuts import render
from django.http import HttpResponse
from . import forms
from . models import StockBalance

# Create your views here.
def invetory(request):
  stock = StockBalance.objects.select_related(
    'product',
    'warehouse',
    'location'
  ).all()
  return render(request, 'invetory/invetory.html', {'stock': stock})

def stock_movement(request):
  form = forms.StockMovementForm()
  return render(request, 'invetory/stockmovement.html', {'form': form})
