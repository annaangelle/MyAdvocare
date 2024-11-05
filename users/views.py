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

from django.urls import reverse
from .models import Profile
@login_required
def select_profile(request):
    """View to select a profile for the logged-in user."""
    # Retrieve all profiles for the current user
    # print(f"User: {request.user}")
    user_profiles = Profile.objects.filter(user=request.user)
    if request.method == "POST":
        selected_profile_id = request.POST.get("profile_id")
        return redirect('medication:dashboard', profile_id=selected_profile_id)
    return render(request, 'users/select_profile.html', {'profiles': user_profiles})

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
from django.views.generic import DetailView
from .models import Profile  # Ensure you have the correct import for your Profile model
from django.urls import reverse_lazy

class ProfileDetailView(DetailView):
    model = Profile
    template_name = 'users/profile_detail.html'  # Adjust the path as necessary
    context_object_name = 'profile'

    def get_queryset(self):
        # Override to filter by the logged-in user
        return Profile.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Any additional context you want to add can be done here
        return context
