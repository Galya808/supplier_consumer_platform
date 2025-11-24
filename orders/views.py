from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Order, OrderItem
from catalog.models import Product
from organizations.models import Organization
from links.models import Link

# Create your views here.
class OrderCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        if not user.organization or user.organization.org_type != 'consumer':
            return Response({"detail": "Forbidden"}, status=403)
        
        supplier_id = request.data.get('supplier_id')
        items = request.data.get('items', [])  # [{ product_id, qty }]

        if not supplier_id or not items:
            return Response({'detail': 'supplier_id and items are required.'}, status=400)
        
        supplier_org = get_object_or_404(Organization, id=supplier_id, org_type='suuplier')

        if not Link.objects.filter(
            consumer_org=user.organization,
            supplier_org=supplier_org,
            status='accepted'
        ).exists():
            return Response({'detail': "Forbidden"}, status=403)
        
        order = Order.objects.create(
            consumer_org=user.organization,
            supplier_org=supplier_org
        )

        for item in items:
            product_id = item.get('product_id')
            qty = item.get('qty')

            if not product_id or not qty or int(qty) <= 0:
                return Response({'detail': 'Bad request'}, status=400)

            product = get_object_or_404(Product, id=product_id, supplier_org=supplier_org)
            
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=int(qty),
                unit_price=product.price
            )
        
        ChatThread.objects.get_or_create(order=order)

        return Response({'order_id': order.id}, status=201)

class CreateComplaintView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        order = get_object_or_404(Order, id=order_id)

        if not request.user.organization or request.user.organization != order.consumer_org:
            return Response({"detail": "Forbidden"}, status=403)

        complaint = Complaint.objects.create(order=order, created_by=user, status='open')

        ChatThread.objects.get_or_create(order=order)

        return Response({"complaint_id": complaint.id, "status": complaint.status}, status=201)


class EscalateComplaintView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, complaint_id):
        complaint = get_object_or_404(Complaint, id=complaint_id)
        order = complaint.order

        if not request.user.organization or request.user.organization != order.supplier_org:
            return Response({"detail": "Forbidden"}, status=403)

        complaint.status = 'in_progress'
        complaint.save(update_fields=['status'])

        return Response({"complaint_id": complaint.id, "status": complaint.status}, status=200)


class ResolveComplaintView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, complaint_id):
        complaint = get_object_or_404(Complaint, id=complaint_id)
        order = complaint.order

        if not request.user.organization or request.user.organization != order.supplier_org:
            return Response({"detail": "Forbidden"}, status=403)

        complaint.status = 'resolved'
        complaint.save(update_fields=['status'])

        return Response({"complaint_id": complaint.id, "status": complaint.status}, status=200)

