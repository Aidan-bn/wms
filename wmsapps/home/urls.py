from django.urls import path

from wmsapps.home import views

urlpatterns = [
  path('', views.home, name='home')
]
