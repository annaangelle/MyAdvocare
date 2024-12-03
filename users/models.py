"""Import abstract user."""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from users.managers import CustomUserManager


class CustomUser(AbstractUser):
    """A custom User model."""

    # Remove the username field and use email instead
    username = None  # Discard the default 'username' field.
    email = models.EmailField(_("email address"), unique=True)  # Email is now the unique identifier
    date_of_birth = models.DateField(null=True, blank=True)  # Add date_of_birth field (optional)
    username = models.CharField(max_length=150, unique=True, null=True)

    USERNAME_FIELD = "email"  # Use email as the unique identifier for login
    REQUIRED_FIELDS = []  # No need for 'username' in REQUIRED_FIELDS since we don't use it.

    objects = CustomUserManager()

    def __str__(self) -> str:
        """Represent the user by their email."""
        return self.email


class Profile(models.Model):
    """A profile model linked to CustomUser."""

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="profiles")
    profile_name = models.CharField(max_length=100)

    def __str__(self):
        """Represent the profile."""
        return f"{self.user.email} - {self.profile_name}"
