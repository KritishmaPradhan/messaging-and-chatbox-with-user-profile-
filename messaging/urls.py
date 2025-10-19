from django.urls import path
from . import views

app_name = 'messaging'

urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('chat/<int:user_id>/', views.chat_view, name='chat'),
    path('send/<int:user_id>/', views.send_message, name='send_message'),
    path('get-messages/<int:user_id>/', views.get_messages, name='get_messages'),
    path('search/', views.search_connections, name='search_connections'),
    path('connections/', views.connections_list, name='connections_list'),
]
