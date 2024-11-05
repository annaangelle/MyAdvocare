"""Accounts app URL Configuration."""

from django.urls import path, include

from users import views as users_views
from . import views
from users import views

# from users import views as users_views

from . import views
from .views import select_profile, use_profile, create_profile, ProfileDetailView

app_name = "users"

urlpatterns = [
    path("signup/", users_views.SignUpView.as_view(), name="signup"),
    path('medications/', include('medication.urls')),  # Medication app URLs
    path('profile/<int:profile_id>/', ProfileDetailView.as_view(), name='profile-detail'),  # This line should now work
    path('profile/select/', select_profile, name='select-profile'),
    path('profile/create/', create_profile, name='create-profile'),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("select-profile/", views.select_profile, name="select_profile"),
    path("use-profile/<int:profile_id>/", views.use_profile, name="use_profile"),
    path("create-profile/", views.create_profile, name="create_profile"),
]
