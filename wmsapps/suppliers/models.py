from django.db import models

# Create your models here.
class Supplier(models.Model):
  code = models.CharField(max_length=30, unique=True)
  name = models.CharField(max_length=200)
  contact_person = models.CharField(max_length=150, blank=True)
  phone = models.CharField(max_length=30)
  email = models.EmailField(blank=True)
  address = models.TextField(blank=True)
  tax_number = models.CharField(max_length=50, blank=True)
  is_active = models.BooleanField(default=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name


  
