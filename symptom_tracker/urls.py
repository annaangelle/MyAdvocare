"""Register symptom_trackers Django app-related URLS here"""

from django.urls import path

from . import views

app_name = "symptom_tracker"

urlpatterns = [
    path("user/profile/<int:profile_id>/dashboard/symptoms/create/", views.CreateSymptomView.as_view(), name="create-symptom"),
    path("user/profile/<int:profile_id>/dashboard/symptoms/", views.ListSymptomView.as_view(), name="symptom-list"),
    path("user/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/", views.DetailSymptomView.as_view(), name="symptom-detail"),
    path("user/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/update/", views.UpdateSymptomView.as_view(), name="update-symptom"),
    path("user/profile/<int:profile_id>/dashboard/symptoms/<int:pk>/delete/", views.DeleteSymptomView.as_view(), name="delete-symptom"),
]
