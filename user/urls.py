from django.urls import path, include
from medication import views as medication_views

from user import views

urlpatterns = [
    path('user/profile/medications/', views.ProfileMedicationView.as_view(), name='profile-medications'),
]
