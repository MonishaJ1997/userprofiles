# users/urls.py
from django.urls import path
from .views import RegisterView, LoginView, ProfileViewV1, ProfileViewV2

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    
    # Versioned profile endpoints
    path('v1/profile/', ProfileViewV1.as_view(), name='profile_v1'),
    path('v2/profile/', ProfileViewV2.as_view(), name='profile_v2'),
]
