from django.db import models

# Create your models here.
class ChatThread(models.Model):
    order = models.OneToOneField("orders.Order", related_name="chat_thread", on_delete=models.CASCADE)

    def __str__(self):
        return f"Chat for Order #{self.order_id}"

class Message(models.Model):
    thread = models.ForeignKey(ChatThread, related_name="messages", on_delete=models.CASCADE)
    sender = models.ForeignKey('accounts.User', related_name="messages", on_delete=models.CASCADE)    
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        
    def __str__(self):
        return f"Message by {self.sender} at {self.created_at}"
