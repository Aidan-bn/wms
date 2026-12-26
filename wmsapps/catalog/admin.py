from django.contrib import admin
from . models import Category, UnitOfMeasurement, Product

# Register your models here.
admin.site.register([Category, UnitOfMeasurement, Product])