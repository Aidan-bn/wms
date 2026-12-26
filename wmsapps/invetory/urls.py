from django.urls import path

from wmsapps.invetory import views

urlpatterns = [
  path('', views.invetory, name='invetory')
]
