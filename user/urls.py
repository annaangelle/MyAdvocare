from django.urls import path, include
from medication import views as medication_views

from user import views

urlpatterns = [
    path('user/list/', views.UserListView.as_view(), name='user_list'),  # This is for the user list
    path('user/create/', views.UserCreateView.as_view(), name='user_create'),
    path('user/<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),
    path('user/<int:pk>/update/', views.UserUpdateView.as_view(), name='user_update'),
    path('user/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
]

#Successful URLs
# http://127.0.0.1:8000/user/
# http://127.0.0.1:8000/user/1/
# http://127.0.0.1:8000/user/create/
# http://127.0.0.1:8000/user/1/update/
# http://127.0.0.1:8000/user/1/delete/

