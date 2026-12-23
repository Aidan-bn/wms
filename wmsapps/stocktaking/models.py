from django.db import models

# Create your models here.
class StockCount(models.Model):
  STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('counting', 'Counting'),
    ('completed', 'Completed'),
    ('approved', 'Approved'),
    ('cancelled', 'Cancelled'),
  ]
  count_number = models.CharField(max_length=50, unique=True)
  warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT)
  conducted_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  count_te = models.TextField()
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
  remarks = models.TextField(blank=True)

  def __str__(self):
    return self.count_number

class StockCountLine(models.Model):
  stock_count = models.ForeignKey(StockCount, on_delete=models.CASCADE, related_name='items')
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT)
  system_quantity = models.DecimalField(max_digits=14, decimal_places=2)
  counted_quantity = models.DecimalField(max_digits=14, decimal_places=2)
  notes = models.TextField(blank=True)

  @property
  def variance(self):
    return self.counted_quantity - self.system_quantity

  def __str__(self):
    return f"{self.stock_count.count_number} - {self.product.name}"

# The system should generate adjustment movements only after the stock count has been approved.
