from django.contrib import admin
from . models import StockTransfer, TransferLine

# Register your models here.
admin.site.register([StockTransfer, TransferLine])
