"""Accounts view."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from users.forms import CustomUserCreationForm, ProfileForm
from users.models import CustomUser, Profile

# from .models import CustomUser, Profile



class SignUpView(CreateView):
    """User registration view."""

    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = "generic_create_update_form.html"
    success_url = reverse_lazy("login")
    extra_context = {"title_text": "Sign Up", "button_text": "Register"}


@login_required
def select_profile(request):
    """View to select a profile for the logged-in user."""
    # Retrieve all profiles for the current user
    # print(f"User: {request.user}")
    user_profiles = Profile.objects.filter(user=request.user)
    return render(request, "select_profile.html", {"profiles": user_profiles})


@login_required
def use_profile(request, profile_id):
    """View to set a selected profile as active in the session."""
    # Ensure the profile belongs to the current user
    profile = get_object_or_404(Profile, id=profile_id, user=request.user)
    request.session["active_profile_id"] = profile.id
    return redirect("dashboard")


@login_required
def create_profile(request):
    """Create a new profile for the logged-in user."""
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user  # Assign the profile to the logged-in user
            profile.save()
            return redirect("users:select_profile")  # Redirect to profile selection page
    else:
        form = ProfileForm()
    return render(request, "create_profile.html", {"form": form})


