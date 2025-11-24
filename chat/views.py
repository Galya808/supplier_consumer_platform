from django.shortcuts import render, get_object_or_404
from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated
from .models import ChatThread, Message
from .serializers import MessageSerializer
from orders.models import Order

class OrderChatView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_thread(self):
        order = get_object_or_404(Order, id=self.kwargs["order_id"])
        thread, _ = ChatThread.objects.get_or_create(order=order)
        return thread, order

    def get_queryset(self):
        thread, order = self.get_thread()

        if not request.user.organization or request.user.organization not in [order.consumer_org, order.supplier_org]:
            return Message.objects.none()

        return thread.messages.all()
    
    def perform_create(self, serializer):
        thread, order = self.get_thread()

        if not request.user.organization or request.user.organization not in [order.consumer_org, order.supplier_org]:
            raise permissions.PermissionDenied("Unable to send messages")

        serializer.save(thread=thread, sender=self.request.user)
    