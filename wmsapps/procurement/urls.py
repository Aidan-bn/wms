from django.urls import path
from wmsapps.procurement import views

urlpatterns = [
  path('', views.order, name='orders')
]