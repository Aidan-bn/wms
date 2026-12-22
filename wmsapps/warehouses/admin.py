from django.contrib import admin
from . models import StorageLocation, Warehouse

# Register your models here.
admin.site.register([StorageLocation, Warehouse])