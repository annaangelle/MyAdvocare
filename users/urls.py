"""Module for designating urls."""
from django.urls import include, path  # noqa: D100

from users import views

app_name = "users"

urlpatterns = [
    # Authentication and Registration
    path("signup/", views.SignUpView.as_view(), name="signup"),
    # Profile-related views
    path("medications/", include("medication.urls")),
    path("user/profile/select/", views.select_profile, name="select-profile"),
    path("user/profile/create/", views.create_profile, name="create-profile"),
    path(
        "user/<int:user_id>/profile/list/",
        views.ProfileListView.as_view(),
        name="profile_list",
    ),
    path(
        "user/<int:user_id>/profile/create/",
        views.ProfileCreateView.as_view(),
        name="profile_create",
    ),
    path(
        "user/<int:user_id>/profile/update/<int:pk>/",
        views.ProfileUpdateView.as_view(),
        name="profile_update",
    ),
    path(
        "user/<int:user_id>/profile/delete/<int:pk>/",
        views.ProfileDeleteView.as_view(),
        name="profile_delete",
    ),
    path(
        "user/<int:user_id>/profile/<int:pk>/",
        views.ProfileDetailView.as_view(),
        name="profile_detail",
    ),
    # User-related views
    #path("/", views.UserListView.as_view(), name="user_list"),  # User list
    path("user/list/", views.UserListView.as_view(), name="user_list"),  # User list
    path("user/create/", views.UserCreateView.as_view(), name="user_create"),  # User creation
    path("user/<int:pk>/", views.UserDetailView.as_view(), name="user_detail"),  # User detail
    path(
        "user/<int:pk>/update/", views.UserUpdateView.as_view(), name="user_update"
    ),  # User update
    path(
        "user/<int:pk>/delete/", views.UserDeleteView.as_view(), name="user_delete"
    ),  # User deletion
]

# urls for user
# user/int (user detail)
# user/create (create user)
# user/int/update (update user)
# user/int/delete (delete user)
# user/list (list of users)

# urls for profile
# user/int/profile/int (profile detail)
# user/int/profile/create (create profile)
# user/int/profile/update/int/ (update profile)
# user/int/profile/delete/int (delete profile)
# user/int/profile/list (list of profiles)
