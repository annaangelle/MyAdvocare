"""Accounts app URL Configuration."""

from django.urls import path

from users import views

# from . import views

# from users import views as users_views

# from . import views

app_name = "users"

urlpatterns = [
    # path("signup/", users_views.SignUpView.as_view(), name="signup"),
    # path('medications/', views.medicationlist, name='medicationlist'),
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
