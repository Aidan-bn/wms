from django.urls import path
from wmsapps.transfers import views

urlpatterns = [
  path('', views.shipment, name='shipment')
]