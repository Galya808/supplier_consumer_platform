from rest_framework import serializers
from django.contrib.auth import get_user_model
from organizations.models import Organization

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    org_name = serializers.CharField(write_only=True)
    role = serializers.ChoiceField(choices=User.ROLE_CHOICES)

    class Meta:
        model = User
        fields = ['username', 'password', 'role', 'org_name']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        org_name = validated_data.pop('org_name')
        role = validated_data.get('role')

        org_type = 'consumer' if role == 'consumer' else 'supplier'

        organization = Organization.objects.create(name=org_name, org_type=org_type)

        user = User.objects.create_user(organization=organization, **validated_data)

        return user