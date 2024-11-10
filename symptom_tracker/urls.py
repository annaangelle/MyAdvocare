"""Register symptom_trackers Django app-related URLS here"""

from django.urls import path

from medication.views import MedicationListView

from . import views

app_name = "symptom_tracker"

urlpatterns = [
    # Symptom related URLs, adjusted for user and profile
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/",
        views.ListSymptomView.as_view(),
        name="symptom-list",
    ),
    # Other symptom-related URLs
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/",
        MedicationListView.as_view(),
        name="medication-list",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/create/",
        views.CreateSymptomView.as_view(),
        name="create-symptom",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/",
        views.DetailSymptomView.as_view(),
        name="symptom-detail",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/update/",
        views.UpdateSymptomView.as_view(),
        name="update-symptom",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/delete/",
        views.DeleteSymptomView.as_view(),
        name="delete-symptom",
    ),
]

# Successful URLs
# http://127.0.0.1:8000/user/1/profile/1/dashboard/
# Unsuccessful URLs
# http://127.0.0.1:8000/user/1/profile/1/dashboard/symptoms/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/symptoms/create/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/symptoms/1/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/symptoms/1/update/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/symptoms/1/delete/
