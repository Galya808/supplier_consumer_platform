from django.db import models

# Create your models here.
class Organization(models.Model):
    ORG_CHOICES = [
        ('consumer', 'Consumer Organization'),
        ('supplier', 'Supplier Company')
    ]

    name = models.CharField(max_length=255)
    org_type = models.CharField(max_length=30, choices=ORG_CHOICES)

    def __str__(self):
        return f"{self.name} [{self.org_type}]"