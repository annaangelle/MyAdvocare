from django.db import models

# Create your models here.
# models.py
from django.db import models
from users.models import Profile  # Assuming Profile model is in users app
from django.contrib.auth import get_user_model

User = get_user_model()


class Dashboard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="dashboards")
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="dashboards")
    # You can add more fields here if necessary, such as settings or preferences for the dashboard

    def __str__(self):
        return f"Dashboard for {self.user} - {self.profile}"
