"""Module for importing message bubbles."""

from django.contrib import messages  # noqa: D100
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from users.forms import CustomUserChangeForm, CustomUserCreationForm, ProfileForm
from users.models import CustomUser, Profile

User = get_user_model()  # Custom user model


# User Views (previously in user/views.py)
class UserListView(ListView):  # noqa: D101
    """List of Users."""

    model = CustomUser
    template_name = "users/user_list.html"
    context_object_name = "users"

    def get_queryset(self):  # noqa: D102
        return User.objects.all()


class UserDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):  # noqa: D101
    """Class for user detail."""

    model = CustomUser
    template_name = "users/user_detail.html"
    context_object_name = "user"

    def test_func(self):  # noqa: D102
        # Allow access only if the logged-in user matches the requested user
        user = self.get_object()
        return self.request.user == user

    def handle_no_permission(self):  # noqa: D102
        # Redirect to user list if unauthorized and add a message
        messages.warning(self.request, "You are not authorized to view this user.")
        return redirect(reverse_lazy("users:user_list"))


class UserCreateView(LoginRequiredMixin, CreateView):  # noqa: D101
    """Class for creating a new user."""

    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = "users/generic_create_update_template.html"
    reverse_lazy("users:user_list")
    extra_context = {"action": "create"}


class UserUpdateView(LoginRequiredMixin, UpdateView):  # noqa: D101
    """Class for updating user information actions."""

    model = CustomUser
    form_class = CustomUserChangeForm
    template_name = "users/generic_create_update_template.html"
    success_url = reverse_lazy("user_list")
    extra_context = {"action": "update"}

    def get_object(self, queryset=None):  # noqa: D102
        obj = super().get_object(queryset)
        if obj != self.request.user:
            raise Http404("You are not authorized to update this user.")
        return obj

    def form_valid(self, form):
        """Save form and redirect to user list page."""
        # Save the form and redirect to the user list page
        form.save()
        return redirect("users:user_list")


class UserDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):  # noqa: D101
    """Actions for deleting user."""

    model = CustomUser
    template_name = "users/user_confirm_delete.html"
    success_url = reverse_lazy("user_list")  # Redirect to dashboard after deletion

    def delete(self, request, *args, **kwargs):  # noqa: D102
        user = self.get_object()
        messages.success(request, f"User {user.email} has been deleted.")
        return super().delete(request, *args, **kwargs)

    def get_object(self, queryset=None):  # noqa: D102
        obj = super().get_object(queryset)
        if obj != self.request.user:
            raise Http404("You are not authorized to delete this user.")
        return obj

    def test_func(self):  # noqa: D102
        # Ensure the user is deleting their own account
        user = self.get_object()
        return self.request.user == user


# Profile Views (from users/views.py)
class SignUpView(CreateView):
    """Class for sign-up."""

    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = "users/generic_create_update_form.html"
    success_url = reverse_lazy("login")
    extra_context = {"title_text": "Sign Up", "button_text": "Register"}


@login_required
def select_profile(request):
    """Select profile."""
    user_profiles = Profile.objects.filter(user=request.user)
    if request.method == "POST":
        selected_profile_id = request.POST.get("profile_id")
        return redirect("medication:dashboard", profile_id=selected_profile_id)
    return render(request, "users/select_profile.html", {"profiles": user_profiles})


@login_required
def use_profile(request, profile_id):
    """Use profile selected."""
    profile = get_object_or_404(Profile, id=profile_id, user=request.user)
    request.session["active_profile_id"] = profile.id
    return redirect("dashboard")


@login_required
def create_profile(request):
    """Create profile."""
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect("users:profile_list")
    else:
        form = ProfileForm()
    return render(request, "users/create_profile.html", {"form": form})


class ProfileCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    """Create profile."""

    model = Profile
    form_class = ProfileForm
    template_name = "users/generic_create_update_form.html"
    extra_context = {"title_text": "Create Profile", "button_text": "Create"}

    def test_func(self):
        """Test if user is authenticated."""
        return self.request.user.is_authenticated

    def handle_no_permission(self):
        """Redirect to login page."""
        if not self.request.user.is_authenticated:
            return redirect("login")
        return super().handle_no_permission()

    def form_valid(self, form):
        """Verify if correct user."""
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        """Direct to list of profiles."""
        return reverse_lazy("users:profile_list", kwargs={"user_id": self.request.user.id})


class ProfileListView(LoginRequiredMixin, ListView):
    """List profiles."""

    model = Profile
    template_name = "users/profile_list.html"

    def get_context_data(self, **kwargs):
        """Get profiles for the user."""
        context = super().get_context_data(**kwargs)
        context["profiles"] = Profile.objects.filter(user=self.request.user)
        return context


class ProfileDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    """Profile detail."""

    model = Profile
    template_name = "users/profile_detail.html"

    def test_func(self):
        """Check of user is authenticated."""
        return self.request.user.is_authenticated

    def handle_no_permission(self):
        """Redirect to login page."""
        if not self.request.user.is_authenticated:
            return redirect("login")
        return super().handle_no_permission()

    def get_context_data(self, **kwargs):
        """Get context data."""
        context = super().get_context_data(**kwargs)
        context["user_id"] = self.object.user.id
        return context


class ProfileUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Update profile actions."""

    model = Profile
    form_class = ProfileForm
    template_name = "users/generic_create_update_form.html"
    extra_context = {"title_text": "Update Profile", "button_text": "Save Changes"}

    def test_func(self):
        """Check if user is authenticated."""
        return self.request.user.is_authenticated

    def handle_no_permission(self):
        """Redirect to login page."""
        if not self.request.user.is_authenticated:
            return redirect("login")
        return super().handle_no_permission()

    def get_success_url(self):
        """Redirect to the profile list page after updating profile."""
        return reverse("users:profile_list", kwargs={"user_id": self.request.user.id})

    """def get_success_url(self):
        Go to update profile page.
        return reverse(
            "users:profile_update", kwargs={"user_id": self.request.user.id, "pk": self.object.id}
        )"""


class ProfileDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Delete profile actions."""

    model = Profile
    template_name = "users/profile_confirm_delete.html"

    def test_func(self):
        """Check if user is authenticated."""
        return self.request.user.is_authenticated and self.get_object().user == self.request.user

    def handle_no_permission(self):
        """Redirect to login."""
        if not self.request.user.is_authenticated:
            return redirect("login")
        return super().handle_no_permission()

    def get_context_data(self, **kwargs):
        """Get context."""
        context = super().get_context_data(**kwargs)
        context["user_id"] = self.object.user.id
        return context

    # Specify success_url to redirect to the profile list after deletion
    def get_success_url(self):
        """Go to user profile list."""
        return reverse_lazy("users:profile_list", kwargs={"user_id": self.request.user.id})


class CustomLoginView(LoginView):
    def get_success_url(self):
        # Redirect to the user's profile list after successful login
        return reverse_lazy("users:profile_list", kwargs={"user_id": self.request.user.id})
