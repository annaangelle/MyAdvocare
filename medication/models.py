from django.contrib.auth import get_user_model
from django.db import models

# from user_profile.models import UserProfile
from django.urls import reverse

from users.models import Profile

User = get_user_model()


# Create your models here.
class Medication(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="medications")
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    date_taken = models.DateField()
    time_taken = models.TimeField()

    def __str__(self):
        return f"{self.name} - {self.dosage}"

    def get_absolute_url(self):
        return reverse("medication:medication-list")
