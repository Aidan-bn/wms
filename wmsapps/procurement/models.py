from django.db import models

# Create your models here.
class PurchaseOrder(models.Model):
  STATUS_CHOICES = [
    ("draft", "Draft"),
    ("submitted", "Submitted"),
    ("approved", "Approved"),
    ("partially_received", "Partially Received"),
    ("received", "Received"),
    ("cancelled", "Cancelled")
  ]
  order_number = models.CharField(max_length=50, unique=True)
  supplier = models.ForeignKey("suppliers.Supplier", on_delete=models.PROTECT)
  warehouse = models.ForeignKey("warehouses.Warehouse", on_delete=models.PROTECT)
  order_date = models.DateField()
  expected_date = models.DateField(null=True, blank=True)
  status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='draft')
  created_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.order_number

class PurchaseOrderLine(models.Model):
  purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  quantity = models.DecimalField(max_digits=12, decimal_places=2)
  unit_price = models.DecimalField(max_digits=12, decimal_places=2)

  def __str__(self):
    return f" {self.purchase_order.order_number} - {self.product.name}"
  
