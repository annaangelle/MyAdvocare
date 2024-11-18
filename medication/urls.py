from django.urls import path
from medication import views
from dashboard.views import dashboard
from .views import (
    MedicationCreateView,
    MedicationDeleteView,
    MedicationDetailView,
    MedicationUpdateView,
    DashboardView,
    MedicationListView,
)

app_name = "medication"  # Namespace for URL patterns

urlpatterns = [
<<<<<<< HEAD
    path('user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/create/', MedicationCreateView.as_view(), name='medication-create'),
    path('user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/delete/', MedicationDeleteView.as_view(), name='medication-delete'),

    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/",views.DashboardView.as_view(),name="profile-dashboard",),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/",views.MedicationListView.as_view(),name="medication-list"),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/create/",MedicationCreateView.as_view(),name="medication-create"),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/",MedicationDetailView.as_view(),name="medication-detail"),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/update/",MedicationUpdateView.as_view(),name="medication-update"),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/delete/",MedicationDeleteView.as_view(),name="medication-delete"),
    path('', views.MedicationListView.as_view(), name='medication-list'),
=======
    #path('', views.MedicationListView.as_view(), name='medication-list'),
>>>>>>> 8341936 ( update)
    path('<int:pk>/', views.MedicationDetailView.as_view(), name='medication-detail'),
    path('medication/<int:pk>/', views.MedicationDetailView.as_view(), name='medication-detail'),

    path('user/<int:user_id>/profile/<int:profile_id>/dashboard/', DashboardView.as_view(), name='dashboard-list'),
    # Add other paths for medication actions (list, create, update, delete) here
    #path('user/<int:user_id>/profile/<int:profile_id>/dashboard/medication/', MedicationListView.as_view(), name='medication-list'),

    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/", views.MedicationListView.as_view(), name="medication-list",),
    path(
        "user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/create/",
        MedicationCreateView.as_view(),
        name="medication-create",
    ),
    path("user/<int:user_id>/profile/<int:profile_id>/dashboard/medications/<int:pk>/",
        views.MedicationDetailView.as_view(),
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
# http://127.0.0.1:8000/user/1/profile/1/dashboard/medications/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/medications/create/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/medications/1/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/medications/1/update/
# http://127.0.0.1:8000/user/1/profile/1/dashboard/medications/1/delete/
