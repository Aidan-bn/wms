from django.urls import path
from wmsapps.reporting import views 

urlpatterns = [
  path('', views.dashboard, name='dashboard'),
  path('report/', views.report, name='report'),
]