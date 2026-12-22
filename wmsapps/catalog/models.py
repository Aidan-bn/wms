from django.db import models

# Create your models here.
class Category(models.Model):
  name = models.CharField(max_length=100, unique=True)
  description = models.TextField(blank=True)

  def __str__(self):
    return self.name

class UnitOfMeasurement(models.Model):
  name = models.CharField(max_length=50)
  abbreviation = models.CharField(max_length=15, unique=True)

  def __str__(self):
    return self.aabbreviation

class Product(models.Model):
  sku = models.CharField(max_length=50, unique=True)
  name = models.CharField(max_length=200)
  category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
  unit = models.ForeignKey(UnitOfMeasurement, on_delete=models.PROTECT)
  description = models.TextField(blank=True)
  barcode = models.CharField(max_length=100, blank=True, null=True, unique=True)
  minimum_stock = models.DecimalField(max_digits=12, decimal_places=2, default=0)
  reorder_level = models.DecimalField(max_digits=12, decimal_places=2, default=0)
  is_active = models.BooleanField(default=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return f"{self.sku} - {self.name}"
