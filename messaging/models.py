from django.db import models
from django.contrib.auth.models import User
from django.db.models import Q

# Create your models here.

class Conversation(models.Model):
    """Model to manage conversations between two users"""
    participant1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations_as_participant1')
    participant2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations_as_participant2')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('participant1', 'participant2')
        verbose_name = "Conversation"
        verbose_name_plural = "Conversations"
        ordering = ['-updated_at']

    def __str__(self):
        return f"Conversation between {self.participant1.username} and {self.participant2.username}"

    @staticmethod
    def get_or_create_conversation(user1, user2):
        """Get or create a conversation between two users"""
        # Ensure consistent ordering to avoid duplicate conversations
        if user1.id > user2.id:
            user1, user2 = user2, user1
        
        conversation, created = Conversation.objects.get_or_create(
            participant1=user1,
            participant2=user2
        )
        return conversation

    @staticmethod
    def get_user_conversations(user):
        """Get all conversations for a user"""
        return Conversation.objects.filter(
            Q(participant1=user) | Q(participant2=user)
        ).order_by('-updated_at')

    def get_other_participant(self, user):
        """Get the other participant in the conversation"""
        if self.participant1 == user:
            return self.participant2
        return self.participant1

    def get_last_message(self):
        """Get the last message in the conversation"""
        return self.messages.order_by('-timestamp').first()

    def get_unread_count(self, user):
        """Get count of unread messages for a user"""
        return self.messages.filter(receiver=user, is_read=False).count()


class Message(models.Model):
    """Model to store individual messages"""
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Message"
        verbose_name_plural = "Messages"
        ordering = ['timestamp']

    def __str__(self):
        return f"Message from {self.sender.username} to {self.receiver.username} at {self.timestamp}"

    def mark_as_read(self):
        """Mark message as read"""
        if not self.is_read:
            self.is_read = True
            from django.utils import timezone
            self.read_at = timezone.now()
            self.save()
