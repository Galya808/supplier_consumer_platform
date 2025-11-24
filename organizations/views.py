from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from organizations.models import Organization
from organizations.serializers import OrganizationSerializer

# Create your views here.
class SupplierListView(generics.ListAPIView):
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Organization.objects.filter(org_type='supplier')