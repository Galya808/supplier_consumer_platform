from rest_framework import serializers
from .models import Link

class LinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Link
        fields = ['id', 'consumer_org', 'supplier_org', 'status', 'created_at']
        read_only_fields = ['consumer_org', 'status', 'created_at']