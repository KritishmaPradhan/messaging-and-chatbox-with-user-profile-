from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Connection

# Create your views here.

def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('messaging:inbox')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('messaging:inbox')
    else:
        form = UserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('messaging:inbox')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('messaging:inbox')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('accounts:login')


@login_required
def profile_view(request):
    """User profile view"""
    return render(request, 'accounts/profile.html')


@login_required
def discover_users(request):
    """Discover users to connect with"""
    # Get all users except current user
    all_users = User.objects.exclude(id=request.user.id)
    
    # Get existing connections
    connected_users = Connection.get_user_connections(request.user)
    
    # Get pending sent requests
    sent_requests = Connection.objects.filter(
        sender=request.user,
        status='pending'
    ).values_list('receiver_id', flat=True)
    
    # Get pending received requests
    received_requests = Connection.objects.filter(
        receiver=request.user,
        status='pending'
    ).values_list('sender_id', flat=True)
    
    # Prepare user data with connection status
    users_data = []
    for user in all_users:
        if user in connected_users:
            status = 'connected'
        elif user.id in sent_requests:
            status = 'pending_sent'
        elif user.id in received_requests:
            status = 'pending_received'
        else:
            status = 'not_connected'
        
        users_data.append({
            'user': user,
            'status': status
        })
    
    context = {
        'users_data': users_data,
    }
    return render(request, 'accounts/discover.html', context)


@login_required
def send_connection_request(request, user_id):
    """Send a connection request to another user"""
    if request.method == 'POST':
        other_user = get_object_or_404(User, id=user_id)
        
        # Can't connect with yourself
        if other_user == request.user:
            return JsonResponse({'error': 'Cannot connect with yourself'}, status=400)
        
        # Check if connection already exists
        existing = Connection.objects.filter(
            sender=request.user,
            receiver=other_user
        ).first() or Connection.objects.filter(
            sender=other_user,
            receiver=request.user
        ).first()
        
        if existing:
            return JsonResponse({'error': 'Connection already exists'}, status=400)
        
        # Create connection request
        Connection.objects.create(
            sender=request.user,
            receiver=other_user,
            status='pending'
        )
        
        messages.success(request, f'Connection request sent to {other_user.username}!')
        return JsonResponse({'success': True})
    
    return JsonResponse({'error': 'Invalid request'}, status=405)


@login_required
def accept_connection(request, connection_id):
    """Accept a connection request"""
    if request.method == 'POST':
        connection = get_object_or_404(Connection, id=connection_id, receiver=request.user)
        connection.status = 'accepted'
        connection.save()
        
        messages.success(request, f'You are now connected with {connection.sender.username}!')
        return JsonResponse({'success': True})
    
    return JsonResponse({'error': 'Invalid request'}, status=405)


@login_required
def reject_connection(request, connection_id):
    """Reject a connection request"""
    if request.method == 'POST':
        connection = get_object_or_404(Connection, id=connection_id, receiver=request.user)
        connection.status = 'rejected'
        connection.save()
        
        messages.info(request, f'Connection request from {connection.sender.username} rejected.')
        return JsonResponse({'success': True})
    
    return JsonResponse({'error': 'Invalid request'}, status=405)


@login_required
def pending_requests(request):
    """View pending connection requests"""
    # Requests you've received
    received = Connection.objects.filter(
        receiver=request.user,
        status='pending'
    )
    
    # Requests you've sent
    sent = Connection.objects.filter(
        sender=request.user,
        status='pending'
    )
    
    context = {
        'received_requests': received,
        'sent_requests': sent,
    }
    return render(request, 'accounts/pending_requests.html', context)
