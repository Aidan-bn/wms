from django.db import models
from django import forms

# Create your models here.
class Warehouse(models.Model):
  code = models.CharField(max_length=20, unique=True)
  name = models.CharField(max_length=150)
  address = models.TextField()
  manager = models.ForeignKey("accounts.User", on_delete=models.SET_NULL, null=True, related_name="managed_warehouses")
  is_active = models.BooleanField(default=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name

class StorageLocation(models.Model):
  warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name="locations")
  code = models.CharField(max_length=30)
  name = models.CharField(max_length=100)
  description = models.TextField(blank=True)
  is_active = models.BooleanField(default=True)

  class Meta:
    constraints = [
      models.UniqueConstraint(
        fields=["warehouse", "code"],
        name="unique_location_per_warehouse"
      )
    ]
  def __str__(self):
    return f"{self.warehouse.code} - {self.code}"

class SearchForm(models.Model):
  subject = forms.CharField(max_length=50)
  