from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.views.generic.edit import CreateView
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)
from .models import Medication
from users.models import Profile
from users.forms import CustomUserCreationForm
from django.views.generic import UpdateView
from django.urls import reverse_lazy, reverse
from .forms import MedicationForm  # Import your form
from .models import Medication
from django.core.exceptions import PermissionDenied

from django.views.generic.edit import CreateView


from django.http import HttpResponseForbidden


class UserProfileOwnershipMixin(UserPassesTestMixin):
    def test_func(self):
        profile_id = self.kwargs.get("profile_id") or self.get_object().profile.id
        try:
            profile = get_object_or_404(Profile, id=profile_id)
        except Profile.DoesNotExist:
            raise ValueError("Profile does not exist.")
        if profile.user != self.request.user:
            return HttpResponseForbidden("You do not have permission to access this resource.")
        return True


class MedicationListView(UserProfileOwnershipMixin, LoginRequiredMixin, ListView):
    model = Medication
    template_name = "medication/medication_list.html"
    login_url = "users:signup"

    def get_queryset(self):
        user = self.request.user
        profile_id = self.kwargs.get("profile_id")

        # Ensure the profile belongs to the logged-in user
        if not user.profiles.filter(id=profile_id).exists():
            raise PermissionDenied("You do not have access to this profile.")

        # Return medications for the authorized profile
        return Medication.objects.filter(profile__id=profile_id, profile__user=user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile_id"] = self.kwargs.get("profile_id")
        context["user_id"] = self.request.user.id  # Pass user_id to the template context
        return context


class MedicationDetailView(UserProfileOwnershipMixin, LoginRequiredMixin, DetailView):
    model = Medication
    template_name = "medication/medication_detail.html"

    def get_object(self):
        medication = super().get_object()

        # If user is not the owner of the medication, raise PermissionDenied
        if medication.profile.user != self.request.user:
            raise PermissionDenied("You do not have access to this medication.")

        return medication

    def handle_no_permission(self):
        # Explicitly handle unauthorized access with a 403 status code
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        raise PermissionDenied("You do not have access to this medication.")


class MedicationCreateView(LoginRequiredMixin, UserProfileOwnershipMixin, CreateView):
    model = Medication
    form_class = MedicationForm
    template_name = "medication/medication_form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        profile = get_object_or_404(Profile, id=self.kwargs["profile_id"])
        form.instance.profile = profile
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        # Pass user_id and profile_id into context for easier access in the template
        context = super().get_context_data(**kwargs)
        context["user_id"] = self.kwargs["user_id"]
        context["profile_id"] = self.kwargs["profile_id"]
        return context

    def get_success_url(self):
        return reverse(
            "medication:medication-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        )


class MedicationUpdateView(LoginRequiredMixin, UserProfileOwnershipMixin, UpdateView):
    model = Medication
    form_class = MedicationForm
    template_name = "medication/medication_form.html"

    def get_queryset(self):
        return Medication.objects.filter(profile__user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile"] = (
            self.object.profile
        )  # Assuming the Medication model has a profile field
        context["user_id"] = self.request.user.id  # Pass the user ID
        context["profile_id"] = self.object.profile.id  # Pass the profile ID
        return context

    def get_success_url(self):
        # Ensure user_id and profile_id are in kwargs
        return reverse(
            "medication:medication-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs


class MedicationDeleteView(LoginRequiredMixin, UserProfileOwnershipMixin, DeleteView):
    model = Medication

    def get_success_url(self):
        return reverse(
            "medication:medication-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        )

    def get_queryset(self):
        return Medication.objects.filter(profile__user=self.request.user)


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "medication/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_id = self.kwargs["profile_id"]
        # Ensure that the profile belongs to the logged-in user
        context["profile"] = get_object_or_404(Profile, id=profile_id, user=self.request.user)
        return context
