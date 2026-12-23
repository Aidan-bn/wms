from django.db import models

# Create your models here.
# Application responsible with goods movements between warehouses

class StockTransfer(models.Model):
  STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('approved', 'Approved'),
    ('in_transit', 'In Transit'),
    ('received', 'Received'),
    ('cancelled', 'Cancelled'),
  ]

  transfer_number = models.CharField(max_length=50, unique=True)
  source_warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT, related_name='outgoing_transfers')
  destination_warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT,related_name='incoming_transfers')
  requested_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  transfer_date = models.DateTimeField(auto_now_add=True)
  status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='draft')
  remarks = models.TextField(blank=True)

  def __str__(self):
    return self.transfer_number

class TransferLine(models.Model):
  transfer = models.ForeignKey(StockTransfer, on_delete=models.CASCADE, related_name='items')
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  source_location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT, related_name='transfer_out_lines')
  destination_location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT, related_name='transfein_lines')
  quantity = models.DecimalField(max_digits=12, decimal_places=2)

  def __str__(self):
    return f"{self.transfer.transfer_number} - {self.product.name}"


# A transfer must produce two stock movements:
# 1. Reduce the stock at the source warehouse.
# 2. Increase the stock at the destination warehouse.
# The stock should not be increased at the destination until the goods are actually received there.