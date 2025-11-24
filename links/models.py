from django.db import models

# Create your models here.
class Link(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    consumer_org = models.ForeignKey("organizations.Organization", related_name='consumer_links', on_delete=models.CASCADE)
    supplier_org = models.ForeignKey("organizations.Organization", related_name='supplier_links', on_delete=models.CASCADE)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('consumer_org', 'supplier_org')

    def __str__(self):
        return f"{self.consumer_org} -> {self.supplier_org} ({self.status})"