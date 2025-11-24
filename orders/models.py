from django.db import models


# Create your models here.
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    consumer_org = models.ForeignKey("organizations.Organization", related_name='consumer_orders', on_delete=models.CASCADE)
    supplier_org = models.ForeignKey("organizations.Organization", related_name='supplier_orders', on_delete=models.CASCADE)

    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} {self.consumer_org} -> {self.supplier_org} ({self.status})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey('catalog.Product', on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} x {self.quantity} (Order #{self.order_id})"


class Complaint(models.Model):
    STATUS_CHOICES = [('open', 'Open'), ('in_progress', 'In progress'), ('resolved', 'Resolved')]

    order = models.ForeignKey(Order, related_name='complaints', on_delete=models.CASCADE)
    created_by = models.ForeignKey('accounts.User', related_name='complaints', on_delete=models.CASCADE)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='open', )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Complaint #{self.id} on Order #{self.order_id} ({self.status})"
