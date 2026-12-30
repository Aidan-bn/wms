from django import forms
from . import models

class StockMovementForm(forms.ModelForm):
  class Meta:
    model = models.StockMovement
    fields = ['product', 'warehouse', 'movement_type', 'quantity', 'reference_number', 'performed_by', 'notes']
    