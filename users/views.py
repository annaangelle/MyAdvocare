"""Accounts view."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from users.forms import CustomUserCreationForm
from users.models import CustomUser

from .models import Medication, Profile


class SignUpView(CreateView):
    """User registration view."""

    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = "generic_create_update_form.html"
    success_url = reverse_lazy("login")
    extra_context = {"title_text": "Sign Up", "button_text": "Register"}


@login_required(login_url="users:signup")
def medicationlist(request):
    profiles = Profile.objects.filter(
        user=request.user
    )  # Handle POST request to add a new medication entry
    if request.method == "POST":
        # Retrieve data from the form
        name = request.POST.get("name")
        dosage = request.POST.get("dosage")
        date_taken = request.POST.get("date_taken")
        time_taken = request.POST.get("time_taken")
        profile_id = request.POST.get("profile")

        # Get the selected profile
        profile = get_object_or_404(Profile, id=profile_id, user=request.user)

        # Save the new medication entry if all fields are provided
        if name and dosage and date_taken and time_taken:
            Medication.objects.create(
                profile=profile,
                name=name,
                dosage=dosage,
                date_taken=date_taken,
                time_taken=time_taken,
            )
            # Redirect to the same page after saving to avoid re-submission on refresh
            return redirect("users:medicationlist")

    # Handle GET request to display existing medications for this profile
    medications = Medication.objects.filter(profile__user=request.user).order_by(
        "-date_taken", "-time_taken"
    )
    return render(request, "medications.html", {"medications": medications, "profiles": profiles})
