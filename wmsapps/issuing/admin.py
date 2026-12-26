from django.contrib import admin
from . models import StockIssue, StockIssueLine

# Register your models here.
admin.site.register([StockIssue, StockIssueLine])