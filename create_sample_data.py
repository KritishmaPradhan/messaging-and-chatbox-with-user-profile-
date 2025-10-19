"""
Script to create sample users and connections for testing the chat platform.
Run this after creating your superuser account.

Usage: python manage.py shell < create_sample_data.py
Or copy and paste into: python manage.py shell
"""

from django.contrib.auth.models import User
from accounts.models import Connection, UserProfile
from messaging.models import Conversation, Message

print("Creating sample data...")

# Create sample users
users_data = [
    {'username': 'alice', 'first_name': 'Alice', 'last_name': 'Johnson', 'email': 'alice@example.com'},
    {'username': 'bob', 'first_name': 'Bob', 'last_name': 'Smith', 'email': 'bob@example.com'},
    {'username': 'charlie', 'first_name': 'Charlie', 'last_name': 'Brown', 'email': 'charlie@example.com'},
    {'username': 'diana', 'first_name': 'Diana', 'last_name': 'Prince', 'email': 'diana@example.com'},
]

created_users = []
for user_data in users_data:
    user, created = User.objects.get_or_create(
        username=user_data['username'],
        defaults={
            'first_name': user_data['first_name'],
            'last_name': user_data['last_name'],
            'email': user_data['email']
        }
    )
    if created:
        user.set_password('password123')  # Set a default password
        user.save()
        print(f"✓ Created user: {user.username}")
    else:
        print(f"- User already exists: {user.username}")
    created_users.append(user)

# Update user profiles
for user in created_users:
    profile = user.profile
    profile.bio = f"Hi, I'm {user.first_name}! Nice to meet you."
    profile.is_verified = True
    profile.verification_status = 'verified'
    profile.save()
    print(f"✓ Updated profile for: {user.username}")

# Create connections between users
connections_data = [
    (created_users[0], created_users[1]),  # Alice <-> Bob
    (created_users[0], created_users[2]),  # Alice <-> Charlie
    (created_users[1], created_users[2]),  # Bob <-> Charlie
    (created_users[1], created_users[3]),  # Bob <-> Diana
    (created_users[2], created_users[3]),  # Charlie <-> Diana
]

for user1, user2 in connections_data:
    # Ensure consistent ordering
    if user1.id > user2.id:
        user1, user2 = user2, user1
    
    connection, created = Connection.objects.get_or_create(
        sender=user1,
        receiver=user2,
        defaults={'status': 'accepted'}
    )
    if created:
        print(f"✓ Created connection: {user1.username} <-> {user2.username}")
    else:
        connection.status = 'accepted'
        connection.save()
        print(f"- Connection already exists: {user1.username} <-> {user2.username}")

# Create some sample messages
if len(created_users) >= 2:
    alice = created_users[0]
    bob = created_users[1]
    
    # Get or create conversation
    conversation = Conversation.get_or_create_conversation(alice, bob)
    
    # Create sample messages
    sample_messages = [
        (alice, bob, "Hey Bob! How are you doing?"),
        (bob, alice, "Hi Alice! I'm doing great, thanks for asking!"),
        (alice, bob, "That's wonderful! Want to grab coffee sometime?"),
        (bob, alice, "Sure! That sounds great. When are you free?"),
        (alice, bob, "How about this weekend?"),
    ]
    
    for sender, receiver, content in sample_messages:
        msg, created = Message.objects.get_or_create(
            conversation=conversation,
            sender=sender,
            receiver=receiver,
            content=content
        )
        if created:
            print(f"✓ Created message from {sender.username} to {receiver.username}")

print("\n" + "="*50)
print("Sample data creation complete!")
print("="*50)
print("\nTest Accounts Created:")
print("-" * 50)
for user in created_users:
    print(f"Username: {user.username:15} Password: password123")
print("-" * 50)
print("\nYou can now login with any of these accounts!")
print("Visit: http://127.0.0.1:8001/accounts/login/")
