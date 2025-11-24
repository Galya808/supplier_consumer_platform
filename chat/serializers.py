from rest_framework import serializers
from .models import Message

# Create your views here.
class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Message
        fields = ["id", "thread", "sender", "text", "created_at"]
        read_only_fields = ["thread", "sender", "created_at"]