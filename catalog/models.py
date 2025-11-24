from django.db import models

# Create your models here.
class Product(models.Model):
    supplier_org = models.ForeignKey("organizations.Organization", related_name="products", on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=50, default='pcs')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.supplier_org})"
