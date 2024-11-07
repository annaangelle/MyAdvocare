from django.urls import path

from medication import views

from .views import (
    DashboardView,
    MedicationCreateView,
    MedicationDeleteView,
    MedicationDetailView,
    MedicationListView,
    MedicationUpdateView,
)

app_name = "medication"  # Namespace for URL patterns

urlpatterns = [
    path(
        "user/profile/<int:profile_id>/dashboard/medications/",
        MedicationListView.as_view(),
        name="medication-list",
    ),
    path(
        "user/profile/<int:profile_id>/dashboard/medications/create/",
        MedicationCreateView.as_view(),
        name="medication-create",
    ),
    path(
        "user/profile/<int:profile_id>/dashboard/medications/<int:pk>/",
        MedicationDetailView.as_view(),
        name="medication-detail",
    ),
    path(
        "user/profile/<int:profile_id>/dashboard/medications/<int:pk>/update/",
        MedicationUpdateView.as_view(),
        name="medication-update",
    ),
    path(
        "user/profile/<int:profile_id>/dashboard/medications/<int:pk>/delete/",
        MedicationDeleteView.as_view(),
        name="medication-delete",
    ),
    path("user/profile/<int:profile_id>/dashboard/", DashboardView.as_view(), name="dashboard"),
]

urlpatterns += [
    path(
        "medications/", views.MedicationListView.as_view(), name="medication-list"
    ),  # Optional if you have a specific profile context
]
