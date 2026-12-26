from django.contrib import admin
from . models import StockBalance, StockMovement

# Register your models here.
admin.site.register([StockMovement, StockBalance])