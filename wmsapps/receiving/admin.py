from django.contrib import admin
from . models import GoodsReceipt, GoodsReceiptLine

# Register your models here.
admin.site.register ([GoodsReceiptLine, GoodsReceipt])
