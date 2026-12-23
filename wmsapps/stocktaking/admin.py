from django.contrib import admin
from . models import StockCount, StockCountLine

# Register your models here.
admin.site.register([StockCount, StockCountLine])
