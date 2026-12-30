from django.urls import path

from wmsapps.invetory import views

urlpatterns = [
  path('', views.invetory, name='invetory'),
  path('movement/', views.stock_movement, name='stockmovement')
]
