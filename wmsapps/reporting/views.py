from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def dashboard(request):
  return render(request, 'reports/dashboard.html')

def report(request):
  return render(request, 'reports/report.html')
