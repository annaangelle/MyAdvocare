from django.urls import path

from symptom_tracker.views import CreateSymptomView

from . import views

app_name = "dashboard"  # Ensure the app name is correct

urlpatterns = [
    path("<int:user_id>/profile/<int:profile_id>/dashboard/", views.dashboard, name="dashboard"),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/",
        views.symptom_tracker,
        name="symptom_tracker",
    ),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/",
        views.medication_tracker,
        name="medication_tracker",
    ),
    path(
        "<int:user_id>/profile/<int:profile_id>/dashboard/symptoms/create/",
        CreateSymptomView.as_view(),
        name="create-symptom",
    ),
]

# Successful URLs
# http://127.0.0.1:8000/user/1/profile/2/dashboard/
