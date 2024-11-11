from django.urls import path, include
from medication import views as medication_views

from user import views

urlpatterns = [
    path('user/list/', views.UserListView.as_view(), name='user_list'),  # This is for the user list
    path('user/create/', views.UserCreateView.as_view(), name='user_create'),
    path('user/', views.UserListView.as_view(), name='user_list'),
    path('user/<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),
    path('user/<int:pk>/update/', views.UserUpdateView.as_view(), name='user_update'),
    path('user/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
]
#urlpatterns = [
 #   path('user/profile/medications/', views.ProfileMedicationView.as_view(), name='profile-medications'),
#]
