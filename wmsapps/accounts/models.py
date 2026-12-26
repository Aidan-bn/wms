from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
  employee_id = models.CharField(max_length=30, unique=True)
  phone = models.CharField(max_length=30, blank=True)
  default_warehouse = models.ForeignKey("warehouses.Warehouse", on_delete=models.SET_NULL, null=True, blank=True, related_name="default_users")

  def __str__(self):
    return self.username
