"""Register symptom_trackers Django app-related URLS here"""

from django.urls import path

from . import views

app_name = "symptom_tracker"

urlpatterns = [
    path("create/", views.CreateSymptomView.as_view(), name="create-symptom"),
    path("", views.ListSymptomView.as_view(), name="symptom-list"),
    path("<int:pk>/", views.DetailSymptomView.as_view(), name="symptom-detail"),
    path("<int:pk>/update", views.UpdateSymptomView.as_view(), name="update-symptom"),
    path("<int:pk>/delete/", views.DeleteSymptomView.as_view(), name="delete-symptom"),
]
