# medication/forms.py
from django import forms

from users.models import Profile  # Import your Profile model

from .models import Medication


class MedicationForm(forms.ModelForm):
    class Meta:
        model = Medication
        fields = ["name", "dosage", "date_taken", "time_taken", "profile"]

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user")  # Get the user from the view
        super().__init__(*args, **kwargs)
        # Filter the profile queryset to only include profiles for the logged-in user
        self.fields["profile"].queryset = Profile.objects.filter(user=user)
