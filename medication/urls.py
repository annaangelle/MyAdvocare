from django.urls import path

from medication import views

from .views import (
    MedicationCreateView,
    MedicationDeleteView,
    MedicationDetailView,
    MedicationUpdateView,
)

app_name = "medication"  # Namespace for URL patterns

urlpatterns = [
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/",
        views.MedicationListView.as_view(),
        name="medication-list",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/create/",
        MedicationCreateView.as_view(),
        name="medication-create",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/",
        MedicationDetailView.as_view(),
        name="medication-detail",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/update/",
        MedicationUpdateView.as_view(),
        name="medication-update",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/delete/",
        MedicationDeleteView.as_view(),
        name="medication-delete",
    ),
]

urlpatterns += [
    path(
        "medications/", views.MedicationListView.as_view(), name="medication-list"
    ),  # Optional if you have a specific profile context
]
# Successful URLs
# http://127.0.0.1:8000/user/1/profile/1/dashboard/
# Unsuccessful URLs
# http://127.0.0.1:8000/user/1/profile/1/dashboard/dashboard/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/dashboard/create/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/dashboard/1/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/dashboard/1/update/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/dashboard/1/delete/
