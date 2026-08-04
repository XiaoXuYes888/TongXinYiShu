from django.urls import path
from .views import RegisterView, LoginView, UserInfoView, UserProfileUpdateView, ChangePasswordView, FeedbackView, AvatarUploadView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('userinfo/', UserInfoView.as_view(), name='userinfo'),
    path('profile/update/', UserProfileUpdateView.as_view(), name='profile-update'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('feedback/', FeedbackView.as_view(), name='feedback'),
    path('avatar/upload/', AvatarUploadView.as_view(), name='avatar-upload'),
]