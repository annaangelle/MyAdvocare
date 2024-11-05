from django.urls import path
from .views import SymptomListView

app_name = 'symptom'  # Ensure the namespace is set

urlpatterns = [
    path('user/profile/<int:profile_id>/symptoms/', SymptomListView.as_view(), name='symptom-list'),
    # Other symptom-related URLs
]