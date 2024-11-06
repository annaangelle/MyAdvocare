from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone
<<<<<<< Updated upstream
from users.models import Profile
from user_profile.models import UserProfile
=======

from users.models import Profile

>>>>>>> Stashed changes
User = get_user_model()

class Symptom(models.Model):
<<<<<<< Updated upstream
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='symptoms')
=======
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="symptoms")

>>>>>>> Stashed changes
    Symptom_Choices = [
        ("abdominal_pain", "Abdominal Pain"),("anxiety", "Anxiety"),("chest_pain", "Chest Pain"),("cough", "Cough"),
        ("dizziness", "Dizziness"),("fatigue", "Fatigue"),("fever", "Fever"),("headache", "Headache"),("insomnia", "Insomnia"),
        ("joint_pain", "Joint Pain"),("muscle_pain", "Muscle Pain"),("nausea", "Nausea"),("rash", "Rash"),
        ("shortness_of_breath", "Shortness of Breath"),("sore_throat", "Sore Throat"),("other", "Other"),
    ]

    Severity_Choices = [
        ("mild", "Mild"),
        ("moderate", "Moderate"),
        ("severe", "Severe"),
    ]

<<<<<<< Updated upstream
    #user_profile = models.ForeignKey(
    #    UserProfile,
    #    on_delete=models.CASCADE,
    #    related_name="symptoms",
    #    null=True,
    #)
=======
>>>>>>> Stashed changes
    symptom_type = models.CharField(max_length=50, choices=Symptom_Choices)
    symptom_severity = models.CharField(max_length=10, choices=Severity_Choices)
    date_logged = models.DateField(default=timezone.now)
    time_logged = models.TimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
<<<<<<< Updated upstream
=======

>>>>>>> Stashed changes
    def __str__(self):
        return f"{self.symptom_type} - {self.symptom_severity}"
