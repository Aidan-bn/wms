from django.db import models

# Create your models here.
# Issuing goods from warehouses to departments, employees or other recipients.

class StockIssue(models.Model):
  STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('approved', 'Approved'),
    ('issued', 'Issued'),
    ('cancelled', 'Cancelled'),
  ]

  issue_number = models.CharField(max_length=50, unique=True)
  warehouse = models.ForeignKey('warehouses.Warehouse', on_delete=models.PROTECT)
  recipient = models.CharField(max_length=150)
  depertment = models.CharField(max_length=150, blank=True)
  issued_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT)
  issue_date = models.DateTimeField(auto_now_add=True)
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
  remarks = models.TextField(blank=True)

  def __str__(self):
    return self.issue_number

class StockIssueLine(models.Model):
  issue = models.ForeignKey(StockIssue, on_delete=models.CASCADE, related_name='items')
  product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
  location = models.ForeignKey('warehouses.StorageLocation', on_delete=models.PROTECT)
  quantity = models.DecimalField(max_digits=12, decimal_places=2)

  def __str__(self):
    return f"{self.issue.issue_number} - {self.product.name}"

  