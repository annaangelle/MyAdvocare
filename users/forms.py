"""Forms for accounts app."""

from django import forms
from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from users.models import CustomUser

from .models import Profile


class CustomUserCreationForm(UserCreationForm):
    """Registration form."""

    class Meta:
        """Meta class."""

        model = CustomUser
        fields = ("first_name", "last_name", "email", "password1", "password2")


class CustomUserChangeForm(UserChangeForm):
    """User profile change view."""

    class Meta:
        """Meta class."""

        model = CustomUser
        fields = ("first_name", "last_name", "email")


class ProfileForm(forms.ModelForm):
    """Form for creating and updating Profile objects."""

    class Meta:  # noqa: D106
        model = Profile
        fields = ["profile_name"]
