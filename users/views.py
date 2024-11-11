"""Accounts view."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from user.mixins import AuthenticatedUserMixin, ProfileOwnerMixin
from users.forms import CustomUserCreationForm, ProfileForm
from users.models import CustomUser, Profile


class SignUpView(CreateView):
    """User registration view."""

    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = "generic_create_update_form.html"
    success_url = reverse_lazy("login")
    extra_context = {"title_text": "Sign Up", "button_text": "Register"}


from .models import Profile


@login_required
def select_profile(request):
    """View to select a profile for the logged-in user."""
    # Retrieve all profiles for the current user
    # print(f"User: {request.user}")
    user_profiles = Profile.objects.filter(user=request.user)
    if request.method == "POST":
        selected_profile_id = request.POST.get("profile_id")
        return redirect("medication:dashboard", profile_id=selected_profile_id)
    return render(request, "users/select_profile.html", {"profiles": user_profiles})


@login_required
def use_profile(request, profile_id):
    """View to set a selected profile as active in the session."""
    # Ensure the profile belongs to the current user
    profile = get_object_or_404(Profile, id=profile_id, user=request.user)
    request.session["active_profile_id"] = profile.id
    return redirect("dashboard")


@login_required  # take out????????????
def create_profile(request):
    """Create a new profile for the logged-in user."""  # type: ignore
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user  # Assign the profile to the logged-in user
            profile.save()
            return redirect("users:profile_list")
            # return redirect("users:select_profile")  # Redirect to profile selection page
    else:
        form = ProfileForm()
    return render(request, "create_profile.html", {"form": form})


# views.py
class ProfileCreateView(AuthenticatedUserMixin, CreateView):
    """Create a new profile for the logged-in user."""

    model = Profile
    form_class = ProfileForm
    template_name = "generic_create_update_form.html"
    success_url = reverse_lazy(
        "users:profile_list", kwargs={"user_id": 1}
    )  # Pass the user_id here dynamically
    extra_context = {"title_text": "Create Profile", "button_text": "Create"}

    def form_valid(self, form):
        """Set the user for the profile to the currently logged-in user."""
        form.instance.user = (
            self.request.user
        )  # This links the profile to the logged-in user (CustomUser)
        return super().form_valid(form)


# views.py
class ProfileListView(AuthenticatedUserMixin, ListView):
    """List all profiles for the logged-in user."""

    model = Profile
    template_name = "profile_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profiles"] = Profile.objects.filter(
            user=self.request.user
        )  # Ensure profiles are for the logged-in user
        return context


class ProfileDetailView(AuthenticatedUserMixin, ProfileOwnerMixin, DetailView):
    """Display details of a specific profile."""

    model = Profile
    template_name = "profile_detail.html"  # Assuming you have this template

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ensure the user_id is passed if needed for other URLs in the template
        context["user_id"] = self.object.user.id
        return context


class ProfileUpdateView(AuthenticatedUserMixin, ProfileOwnerMixin, UpdateView):
    """Update an existing profile."""

    model = Profile
    form_class = ProfileForm
    template_name = "generic_create_update_form.html"
    # success_url = reverse_lazy("users:profile_list")
    extra_context = {"title_text": "Update Profile", "button_text": "Save Changes"}

    def get_success_url(self):
        # Retrieve the current user and profile object from `self.object`
        user_id = self.request.user.id
        profile_id = self.object.id
        return reverse_lazy("users:profile_update", kwargs={"user_id": user_id, "pk": profile_id})


class ProfileDeleteView(AuthenticatedUserMixin, ProfileOwnerMixin, DeleteView):
    """Delete an existing profile."""

    model = Profile
    template_name = "profile_confirm_delete.html"
    success_url = reverse_lazy("users:profile_list")
