"""User profile app URL."""

from django.urls import path
from medication import views as medication_views

from . import views

app_name = "user_profile"

urlpatterns = [
    path("profile/", views.UserProfileDetailView.as_view(), name="profile_detail"),
    path("profile/update/", views.UserProfileUpdateView.as_view(), name="profile_update"),
    path(
        "user/profile/<int:profile_id>/medications/",
        medication_views.MedicationListView.as_view(),
        name="medication-list",
    ),
    path(
        "user/profile/medications/create/",
        medication_views.MedicationCreateView.as_view(),
        name="medication-create",
    ),
    path(
        "user/profile/medications/<int:pk>/update/",
        medication_views.MedicationUpdateView.as_view(),
        name="medication-update",
    ),
    path(
        "user/profile/medications/<int:pk>/delete/",
        medication_views.MedicationDeleteView.as_view(),
        name="medication-delete",
    ),
]
