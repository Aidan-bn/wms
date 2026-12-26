from django.db import models
from django.db.models import Q 

# Create your models here.
# Stock balances and stock movements.

class StockBalance(models.Model):
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT, related_name='stock_balances')
  warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT)
  location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT)
  quantity = models.DecimalField(max_digits=14, decimal_places=2, default=0)
  updated_at = models.DateTimeField(auto_now=True)

  class Meta:
    constraints = [
      models.UniqueConstraint(
        fields=['product', 'location'],
        name='unique_product_location_stock'
      ),
      models.CheckConstraint(
        condition=Q(quantity__gte=0),
        name='stock_quantity_nonnegative'
      )
    ]

    def __str__(self):
      return f"{self.product.name} - {self.quantity}"

class StockMovement(models.Model):
  MOVEMENT_TYPES = [
    ('IN', 'Stock In'),
    ('OUT', 'Stock Out'),
    ('TRANSFER_IN', 'Transfer In'),
    ('TRANSFER_OUT', 'Transfer Out'),
    ('ADJUSTMENT', 'Adjustment'),
  ]

  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  warehouse = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT)
  movement_type = models.CharField(max_length=20, choices=MOVEMENT_TYPES)
  quantity = models.DecimalField(max_digits=14, decimal_places=2)
  reference_number = models.CharField(max_length=50)
  performed_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  notes = models.TextField(blank=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created_at']

  def __str__(self):
    return f"{self.product.name} - {self.movement_type}"