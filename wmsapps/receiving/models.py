from django.db import models

# Create your models here.
class GoodsReceipt(models.Model):
  STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('confirmed', 'Confirmed'),
    ('cancelled', 'Cancelled'),
  ]
  receipt_number = models.CharField(max_length=50, unique=True)
  purchase_order = models.ForeignKey('procurement.PurchaseOrder', on_delete=models.PROTECT, related_name='receipts', null=True, blank=True)
  warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT)
  receive_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  received_date = models.DateTimeField(auto_now_add=True)
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
  remarks = models.TextField(blank=True)

  def __str__(self):
    return self.receipt_number

class GoodsReceiptLine(models.Model):
  receipt = models.ForeignKey(GoodsReceipt, on_delete=models.CASCADE, related_name='items')
  purchase_order_line = models.ForeignKey('procurement.PurchaseOrderLine', on_delete=models.PROTECT, null=True, blank=True)
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT)
  quantity = models.DecimalField(max_digits=12, decimal_places=2)
  remarks = models.TextField(blank=True)

  def __tr__(self):
    return f"{self.receipt.receipt_number} - {self.product.name}"
  