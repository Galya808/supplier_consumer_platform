from django.contrib import admin
from .models import Order, OrderItem, Complaint

# Register your models here.
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Complaint)