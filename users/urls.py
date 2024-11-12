"""Accounts app URL Configuration."""

from django.urls import include, path

from users import views

# from users import views as users_views
from . import views
from .views import select_profile, use_profile, create_profile, ProfileDetailView, SignUpView
from .views import select_profile, use_profile, create_profile, ProfileDetailView, SignUpView
from django.urls import path
from . import views
from user.views import UserCreateView
app_name = "users"

urlpatterns = [
    # SignUp view
    path("signup/", SignUpView.as_view(), name="signup"),
    # Medications app URLs
    path("medications/", include("medication.urls")),
    # Profile select and create
    path("user/profile/select/", select_profile, name="select-profile"),
    path("user/profile/create/", create_profile, name="create-profile"),
    # User creation view
    # path('user/', UserCreateView.as_view(), name='user_create'),  # User creation URL
    # Profile list view for a specific user
    path(
        "user/<int:user_id>/profile/list/", views.ProfileListView.as_view(), name="profile_list"
    ),  # Profile list for user
    # Profile create, update, and delete views
    path(
        "user/<int:user_id>/profile/create/",
        views.ProfileCreateView.as_view(),
        name="profile_create",
    ),  # Create profile for user
    # path('user/<int:user_id>/profile/select/', views.select_profile.as_view(), name='profile_create'),  # Create profile for user
    path(
        "user/<int:user_id>/profile/update/<int:pk>/",
        views.ProfileUpdateView.as_view(),
        name="profile_update",
    ),  # Update profile for user
    path(
        "user/<int:user_id>/profile/delete/<int:pk>/",
        views.ProfileDeleteView.as_view(),
        name="profile_delete",
    ),  # Delete profile for user
    # Profile detail view
    path(
        "user/<int:user_id>/profile/<int:pk>/", ProfileDetailView.as_view(), name="profile_detail"
    ),
]
# Successful URLs
# http://127.0.0.1:8000/user/1/profile/create/
# http://127.0.0.1:8000/user/1/profile/update/1/
# http://127.0.0.1:8000/user/
# http://127.0.0.1:8000/user/1/profile/delete/1/
# http://127.0.0.1:8000/user/1/profile/1/
# http://127.0.0.1:8000/user/1/profile/list/
