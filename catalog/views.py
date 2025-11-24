from django.shortcuts import render
from django.core.exceptions import PermissionDenied
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Product
from .serializers import ProductSerializer

# Create your views here.
class ProductCreateView(generics.CreateAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        if not self.request.user.organization or self.request.user.organization.org_type != 'supplier':
            raise PermissionDenied("Error")
        
        serializer.save(supplier_org=self.request.user.organization)


class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        supplier_id = self.kwargs['supplier_id']
        queryset = Project.objects.filter(supplier_org_id=supplier_id)

        category = self.request.query_param.get('category')
        min_price = self.request.query_param.get('min_price')
        max_price = self.request.query_param.get('max_price')
        search = self.request.query_param.get('search')
        ordering = self.request.query_param.get('ordering')

        if category:
            queryset = queryset.filter(category_id=category)
        
        if min_price:
            queryset = queryset.filter(price__get=min_price)
        
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        if search:
            queryset = queryset.filter(Q(name__icontains=search) | Q(description__icontains=search))

        if ordering:
            queryset = queryset.order_by(ordering)

        return qs