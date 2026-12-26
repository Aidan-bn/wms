from django.contrib import admin
from . models import PurchaseOrder, PurchaseOrderLine

# Register your models here.
admin.site.register([PurchaseOrder, PurchaseOrderLine])