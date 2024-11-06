from django.urls import path, include
from medication import views as medication_views

from user import views

urlpatterns = [
    path('create/', views.UserCreateView.as_view(), name='user_create'),
    path('', views.UserListView.as_view(), name='user_list'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),
    path('<int:pk>/update/', views.UserUpdateView.as_view(), name='user_update'),
    path('<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
]
urlpatterns = [
    path('user/profile/medications/', views.ProfileMedicationView.as_view(), name='profile-medications'),
]
