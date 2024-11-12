from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect

from medication.models import Medication
from symptom_tracker.models import Symptom
from users.models import Profile  # Import relevant models for ownership checks


class AnonymousUserMixin(UserPassesTestMixin):
    """Restrict view access to anonymous (not logged in) users."""

    def test_func(self):
        return not self.request.user.is_authenticated

    def handle_no_permission(self):
        # Redirect authenticated users to the profile dashboard
        return redirect("/user/profile/select/")


class AuthenticatedUserMixin(LoginRequiredMixin):
    """Restrict view access to authenticated (logged in) users only."""

    login_url = "/login/"  # Redirects to login page if user not logged in


class ProfileOwnerMixin(UserPassesTestMixin):
    """Restrict access to views if the user does not own the profile."""

    def test_func(self):
        profile = get_object_or_404(Profile, id=self.kwargs["pk"])
        return profile.user == self.request.user  # Assuming `user` is the FK on `Profile`

    def handle_no_permission(self):
        return redirect("/user/profile/list/")


# Define other relevant mixins here (e.g., role-based mixins if you have different user roles)
class MedicationOwnerMixin(UserPassesTestMixin):
    """Restrict access to medication views if the user does not own the profile linked to the medication."""

    def test_func(self):
        medication = get_object_or_404(Medication, id=self.kwargs["pk"])
        return medication.profile.user == self.request.user

    def handle_no_permission(self):
        # Redirect unauthorized users to the medication list for the profile
        profile_id = self.kwargs.get('profile_id')
        return redirect(f'/user/profile/{profile_id}/medications/')
    
class SymptomOwnerMixin(UserPassesTestMixin):
    """Restrict access to medication views if the user does not own the profile linked to the medication."""

    def test_func(self):
        symptom = get_object_or_404(Symptom, id=self.kwargs["pk"])
        return symptom.profile.user == self.request.user

    def handle_no_permission(self):
        # Redirect unauthorized access to the symptom list for the profile
        return redirect(f'/user/profile/{self.kwargs["profile_id"]}/symptoms/')


class SymptomListOwnerMixin(UserPassesTestMixin):
    """Restrict access to symptom views if the user does not own the profile linked to the symptom."""

    def test_func(self):
        # Check if this is a List view without 'pk'
        if "pk" in self.kwargs:
            symptom = get_object_or_404(Symptom, id=self.kwargs["pk"])
            return symptom.profile.user == self.request.user
        else:
            # Use profile_id to verify ownership for list views
            profile = get_object_or_404(Profile, id=self.kwargs["profile_id"])
            return profile.user == self.request.user

    def handle_no_permission(self):
        # Redirect unauthorized access to the symptom list for the profile
        return redirect(
            f'/user/{self.request.user.id}/profile/{self.kwargs["profile_id"]}/symptoms/'
        )
