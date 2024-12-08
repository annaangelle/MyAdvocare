from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from users.models import Profile

from .models import Symptom


class UserProfileOwnershipMixin(UserPassesTestMixin):
    def test_func(self):
        # Retrieve profile_id from the view kwargs and check ownership
        profile_id = self.kwargs.get("profile_id") or self.get_object().profile.id
        profile = get_object_or_404(Profile, id=profile_id)
        return profile.user == self.request.user


# Create your views here.
"""class CreateSymptomView(LoginRequiredMixin, UserProfileOwnershipMixin, CreateView):
    model = Symptom
    fields = ["profile", "symptom_type", "symptom_severity", "notes"]
    # success_url = reverse_lazy("symptom_tracker:symptom-list")
    template_name = "symptom_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Limit profile choices to those of the logged-in user
        form.fields["profile"].queryset = self.request.user.profiles.all()
        return form

    def get_success_url(self):
        # Pass both user_id and profile_id to the success URL
        return reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        ) """


class CreateSymptomView(LoginRequiredMixin, UserProfileOwnershipMixin, CreateView):
    model = Symptom
    fields = ["symptom_type", "symptom_severity", "notes"]  # Removed 'profile' from here
    template_name = "symptom_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # No need to limit profile choices because we're removing the profile field
        return form

    def form_valid(self, form):
        # Fetch the profile based on profile_id passed in the URL
        profile = get_object_or_404(Profile, id=self.kwargs["profile_id"], user=self.request.user)

        # Assign the profile to the symptom being created
        form.instance.profile = profile

        # Now save the symptom linked to that profile
        return super().form_valid(form)

    def get_success_url(self):
        # After the symptom is saved, redirect to the symptom list for the same profile
        return reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        )


class ListSymptomView(LoginRequiredMixin, ListView):
    model = Symptom
    template_name = "symptom_list.html"
    context_object_name = "symptoms"

    def get_queryset(self):
        user_id = self.kwargs["user_id"]
        profile_id = self.kwargs["profile_id"]
        profile = get_object_or_404(Profile, id=profile_id, user_id=user_id)
        return Symptom.objects.filter(profile=profile)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add user_id and profile_id to the context
        context["user_id"] = self.kwargs["user_id"]
        context["profile_id"] = self.kwargs["profile_id"]
        return context


class DetailSymptomView(LoginRequiredMixin, UserProfileOwnershipMixin, DetailView):
    model = Symptom
    template_name = "symptom_detail.html"


class UpdateSymptomView(LoginRequiredMixin, UserProfileOwnershipMixin, UpdateView):
    model = Symptom
    fields = ["symptom_type", "symptom_severity", "notes"]
    # success_url = reverse_lazy("symptom_tracker:symptom-list")
    template_name = "symptom_form.html"

    def get_success_url(self):
        # Use self.object to get the updated symptom and its profile_id
        return reverse(
            "symptom_tracker:symptom-list",
            kwargs={
                "user_id": self.kwargs["user_id"],
                "profile_id": self.kwargs["profile_id"],
            },
        )

    def get_context_data(self, **kwargs):
        # Pass user_id and profile_id into context for easier access in the template
        context = super().get_context_data(**kwargs)
        context["user_id"] = self.kwargs["user_id"]
        context["profile_id"] = self.kwargs["profile_id"]
        return context


class DeleteSymptomView(LoginRequiredMixin, UserProfileOwnershipMixin, DeleteView):
    model = Symptom
    template_name = "symptom_delete.html"

    def get_success_url(self):
        # Ensure user_id and profile_id are in kwargs
        return reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.kwargs["user_id"], "profile_id": self.kwargs["profile_id"]},
        )

    def get_context_data(self, **kwargs):
        # Pass user_id and profile_id into context for easier access in the template
        context = super().get_context_data(**kwargs)
        context["user_id"] = self.kwargs["user_id"]
        context["profile_id"] = self.kwargs["profile_id"]
        return context
