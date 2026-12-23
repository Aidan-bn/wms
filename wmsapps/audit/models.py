from django.db import models

# Create your models here.
class AuditLog(models.Model):
  ACTION_TYPES = [
    ('CREATE', 'Create'),
    ('UPDATE', 'Update'),
    ('DELETE', 'Delete'),
    ('APPROVED', 'Approved'),
    ('CANCEL', 'Cancel'),
    ('LOGIN', 'Login'),
    ('LOGOUT', 'Logout'),
  ]

  user = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True)
  action = models.CharField(max_length=20, choices=ACTION_TYPES)
  model_name = models.CharField(max_length=100)
  object_id = models.CharField(max_length=100)
  description = models.TextField(blank=True)
  old_values = models.JSONField(null=True, blank=True)
  new_values = models.JSONField(null=True, blank=True)
  ip_address = models.GenericIPAddressField(null=True, blank=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created_at']

  def __str__(self):
    return f"{self.user} - {self.action} - {self.model_name}"
    