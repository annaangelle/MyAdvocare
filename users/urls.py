"""Accounts app URL Configuration."""

from django.urls import path, include

from users import views

# from . import views

# from users import views as users_views

from . import views
from .views import select_profile, use_profile, create_profile, ProfileDetailView

app_name = "users"

urlpatterns = [
    # path("signup/", users_views.SignUpView.as_view(), name="signup"),
    # path('medications/', views.medicationlist, name='medicationlist'),
    path("signup/", users_views.SignUpView.as_view(), name="signup"),
    path('medications/', include('medication.urls')),  # Medication app URLs
    path('profile/<int:profile_id>/', ProfileDetailView.as_view(), name='profile-detail'),  # This line should now work
    path('profile/select/', select_profile, name='select-profile'),
    path('profile/create/', create_profile, name='create-profile'),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("select-profile/", views.select_profile, name="select_profile"),
    path("use-profile/<int:profile_id>/", views.use_profile, name="use_profile"),
    path("create-profile/", views.create_profile, name="create_profile"),
    # CRUD URL profiles
    path("profile/create/", views.ProfileCreateView.as_view(), name="profile_create"),
    path("profile/list/", views.ProfileListView.as_view(), name="profile_list"),
    path("profile/<int:pk>/", views.ProfileDetailView.as_view(), name="profile_detail"),
    path("profile/update/<int:pk>/", views.ProfileUpdateView.as_view(), name="profile_update"),
    path("profile/delete/<int:pk>/", views.ProfileDeleteView.as_view(), name="profile_delete"),
]
