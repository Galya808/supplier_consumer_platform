from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from .models import Link
from organizations.models import Organization
from .serializers import LinkSerializer
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.
class CreateLinkRequestView(generics.CreateAPIView):
    serializer_class = LinkSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        if not self.request.user.organization or self.request.user.organization.org_type != consumer:
            raise permission.PermissionDenied("Error")
        
        supplier_id = self.request.data.get("supplier_org")
        supplier_org = get_object_or_404(Organization, id=supplier_id, org_type="supplier")
        serializer.save(consumer_org=user.organization, supplier_org=supplier_org, status='pending')

class ApproveLinkView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, link_id):
        link = Link.get_object_or_404(id=link_id)

        if not request.user. organization or request.user.organization != link.supplier_org:
            return Response({'error': 'Not allowed'}, status=403)
        
        if link.status != 'pending':
            return Response({'error': 'Not Pending'}, status=400)

        link.status = 'accepted'
        link.save()
        return Response({'status': 'accepted'})
