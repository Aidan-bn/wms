from django.db import models

# Create your models here.
class SavedReport(models.Model):
  REPORT_TYPES = [
    ('stock', 'Stock Report'),
    ('movement', 'Stock Movement Report'),
    ('receiving', 'Receiving Report'),
    ('issueing', 'Issuing Report'),
    ('transfer', 'Transfer Report'),
    ('valuation', 'Stock Valuation Report'),
  ]
  name = models.CharField(max_length=150)
  report_type = models.CharField(max_length=30, choices=REPORT_TYPES)
  created_by = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
  filters = models.JSONField(default=dict, blank=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name

#   Reports we will implement later:
# - Current stock by warehouse.
# - Stock by product.
# - Low-stock report.
# - Stock movement history.
# - Goods received report.
# - Goods issued report.
# - Warehouse transfer report.
# - Stock valuation report.