"""Import mixins for login and user passes test."""
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect

from medication.models import Medication
from symptom_tracker.models import Symptom
from users.models import Profile  # Import relevant models for ownership checks


class AnonymousUserMixin(UserPassesTestMixin):
    """Restrict view access to anonymous (not logged in) users."""

    def test_func(self):
        """User not authenticated."""
        return not self.request.user.is_authenticated


    def handle_no_permission(self):
        """Redirect to profile selection."""
        # Redirect authenticated users to the profile selection page
        return redirect("users:select-profile")


class AuthenticatedUserMixin(LoginRequiredMixin):
    """Restrict view access to authenticated (logged in) users only."""

    login_url = "/login/"  # Redirects to login page if user not logged in


class ProfileOwnerMixin(UserPassesTestMixin):
    """Restrict access to views if the user does not own the profile or medication."""

    def test_func(self):
        """Deny profile user doesn't have access to."""
        profile = get_object_or_404(Profile, id=self.kwargs["profile_id"])
        if profile.user != self.request.user:
            raise PermissionDenied("You do not have access to this profile or medication.")
        return True


    def handle_no_permission(self):
        """Redirect to profile list."""
        # Redirect unauthorized users to their profile list
        return redirect("users:profile_list", user_id=self.request.user.id)

class MedicationOwnerMixin(UserPassesTestMixin):
    """Restrict access to medication views if user doesn't own the profile linked to medication."""

    def test_func(self):
        """Test medication permission."""
        medication = get_object_or_404(Medication, id=self.kwargs["pk"])
        return medication.profile.user == self.request.user


    def handle_no_permission(self):
        """Redirect to medication dashboard."""
        # Redirect unauthorized users to the medication list for the profile
        profile_id = self.kwargs.get("profile_id")
        return redirect("medication:dashboard", profile_id=profile_id)


class SymptomOwnerMixin(UserPassesTestMixin):
    """Restrict access to symptom views if the user doesn't own the profile linked to symptom."""

    def test_func(self):
        """Check symptom permission."""
        symptom = get_object_or_404(Symptom, id=self.kwargs["pk"])
        return symptom.profile.user == self.request.user


    def handle_no_permission(self):
        """Redirect to symptom dashboard."""
        # Redirect unauthorized access to the symptom list for the profile
        profile_id = self.kwargs.get("profile_id")
        return redirect("symptom:dashboard", profile_id=profile_id)
