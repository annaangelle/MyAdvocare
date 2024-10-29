"""Accounts models."""
from django.contrib.auth import get_user_model

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from users.managers import CustomUserManager


class CustomUser(AbstractUser):
    """A custom User model.

    Arguments:
    ---------
    AbstractUser : class
        Django's `AbstractUser` class.

    Returns:
    -------
    object:
        `CustomUser` model.

    """

    username = None
    email = models.EmailField(_("email address"), unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self) -> str:
        """Get the string representation of the object.

        Returns:
        -------
        str
            The unique identifier of the model, `email`.

        """
        return self.email

class Medication(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='medications', null=True)
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    date_taken = models.DateField()
    time_taken = models.TimeField()

    def __str__(self):
        return f"{self.name} - {self.dosage}"