from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.db.models import Q, Max
from django.utils import timezone
from .models import Conversation, Message
from accounts.models import Connection

# Create your views here.

@login_required
def inbox(request):
    """Display all conversations for the logged-in user"""
    conversations = Conversation.get_user_conversations(request.user)
    
    # Prepare conversation data with last message and unread count
    conversation_data = []
    for conv in conversations:
        other_user = conv.get_other_participant(request.user)
        last_message = conv.get_last_message()
        unread_count = conv.get_unread_count(request.user)
        
        conversation_data.append({
            'conversation': conv,
            'other_user': other_user,
            'last_message': last_message,
            'unread_count': unread_count
        })
    
    context = {
        'conversation_data': conversation_data,
    }
    return render(request, 'messaging/inbox.html', context)


@login_required
def chat_view(request, user_id):
    """Display chat interface with a specific user"""
    other_user = get_object_or_404(User, id=user_id)
    
    # Check if users are connected
    if not Connection.are_connected(request.user, other_user):
        return redirect('messaging:inbox')
    
    # Get or create conversation
    conversation = Conversation.get_or_create_conversation(request.user, other_user)
    
    # Get all messages in the conversation
    messages = conversation.messages.all()
    
    # Mark all received messages as read
    unread_messages = messages.filter(receiver=request.user, is_read=False)
    for msg in unread_messages:
        msg.mark_as_read()
    
    context = {
        'conversation': conversation,
        'other_user': other_user,
        'messages': messages,
    }
    return render(request, 'messaging/chat.html', context)


@login_required
def send_message(request, user_id):
    """Send a message to another user (AJAX endpoint)"""
    if request.method == 'POST':
        other_user = get_object_or_404(User, id=user_id)
        
        # Check if users are connected
        if not Connection.are_connected(request.user, other_user):
            return JsonResponse({'error': 'You are not connected with this user'}, status=403)
        
        content = request.POST.get('content', '').strip()
        
        if not content:
            return JsonResponse({'error': 'Message content cannot be empty'}, status=400)
        
        # Get or create conversation
        conversation = Conversation.get_or_create_conversation(request.user, other_user)
        
        # Create message
        message = Message.objects.create(
            conversation=conversation,
            sender=request.user,
            receiver=other_user,
            content=content
        )
        
        # Update conversation timestamp
        conversation.updated_at = timezone.now()
        conversation.save()
        
        return JsonResponse({
            'success': True,
            'message': {
                'id': message.id,
                'content': message.content,
                'timestamp': message.timestamp.strftime('%I:%M %p'),
                'sender': message.sender.username,
            }
        })
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)


@login_required
def get_messages(request, user_id):
    """Get all messages with a specific user (AJAX endpoint)"""
    other_user = get_object_or_404(User, id=user_id)
    
    # Check if users are connected
    if not Connection.are_connected(request.user, other_user):
        return JsonResponse({'error': 'You are not connected with this user'}, status=403)
    
    # Get conversation
    conversation = Conversation.get_or_create_conversation(request.user, other_user)
    
    # Get messages
    messages = conversation.messages.all()
    
    # Mark unread messages as read
    unread_messages = messages.filter(receiver=request.user, is_read=False)
    for msg in unread_messages:
        msg.mark_as_read()
    
    messages_data = [{
        'id': msg.id,
        'content': msg.content,
        'timestamp': msg.timestamp.strftime('%I:%M %p'),
        'date': msg.timestamp.strftime('%B %d, %Y'),
        'sender': msg.sender.username,
        'is_own': msg.sender == request.user
    } for msg in messages]
    
    return JsonResponse({'messages': messages_data})


@login_required
def search_connections(request):
    """Search for connections to start a chat"""
    query = request.GET.get('q', '').strip()
    
    if not query:
        return JsonResponse({'results': []})
    
    # Get user's connections
    connected_users = Connection.get_user_connections(request.user)
    
    # Filter connections by search query
    results = []
    for user in connected_users:
        if query.lower() in user.username.lower() or \
           query.lower() in user.first_name.lower() or \
           query.lower() in user.last_name.lower():
            results.append({
                'id': user.id,
                'username': user.username,
                'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
            })
    
    return JsonResponse({'results': results})


@login_required
def connections_list(request):
    """Display all connections for starting a new chat"""
    connected_users = Connection.get_user_connections(request.user)
    
    context = {
        'connections': connected_users,
    }
    return render(request, 'messaging/connections_list.html', context)
