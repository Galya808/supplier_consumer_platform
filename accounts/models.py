from django.contrib.auth.models import AbstractUser
from django.db import models
from rest_framework.permissions import BasePermission

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = [
        ('consumer', 'Consumer'),
        ('supplier', 'Supplier'),
        ('admin', 'Admin'),
    ]

    role = models.CharField(max_length=30, choices=ROLE_CHOICES)

    organization = models.ForeignKey('organizations.Organization', on_delete=models.SET_NULL, null=True, blank=True, related_name='users')

    def __str__(self):
        return f"{self.username} ({self.role})"

class IsSupplierOwner(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'SUPPLIER_OWNER'