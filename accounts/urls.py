from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('discover/', views.discover_users, name='discover'),
    path('requests/', views.pending_requests, name='pending_requests'),
    path('connect/<int:user_id>/', views.send_connection_request, name='send_request'),
    path('accept/<int:connection_id>/', views.accept_connection, name='accept_connection'),
    path('reject/<int:connection_id>/', views.reject_connection, name='reject_connection'),
]
