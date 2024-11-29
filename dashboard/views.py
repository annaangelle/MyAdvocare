from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseForbidden
from .models import Profile
from symptom_tracker.models import Symptom
from medication.models import Medication

from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request, user_id, profile_id):
    profile = get_object_or_404(Profile, id=profile_id, user_id=user_id)

    if request.user != profile.user:
        return HttpResponseForbidden("You do not have permission to access this profile.")

    return render(request, "dashboard/dashboard.html", {"profile": profile})


# Symptom tracker view
def symptom_tracker(request, user_id, profile_id):
    # Retrieve the profile and associated symptoms (or handle case where there are none)
    symptoms = Symptom.objects.filter(profile_id=profile_id)

    # Pass the symptoms and profile data to the template
    return render(
        request,
        "symptom_tracker/symptom_list.html",
        {
            "symptoms": symptoms,
            "user_id": user_id,
            "profile_id": profile_id,
        },
    )


# Medication tracker view


def medication_tracker(request, user_id, profile_id):
    profile = get_object_or_404(Profile, id=profile_id, user_id=user_id)

    if request.user != profile.user:
        return HttpResponseForbidden("You do not have permission to access this profile.")

    medications = Medication.objects.filter(profile_id=profile_id)
    return render(
        request,
        "medication_list.html",
        {
            "medications": medications,
            "profile_id": profile_id,
        },
    )


from django.views.generic.edit import CreateView
from symptom_tracker.models import Symptom
from users.models import Profile


class CreateSymptomView(CreateView):
    model = Symptom
    fields = ["symptom_type", "symptom_severity", "notes"]  # List the fields you want in the form
    template_name = "dashboard/create_symptom.html"  # Your template path

    def form_valid(self, form):
        # Ensure the form is tied to the correct profile
        profile = Profile.objects.get(id=self.kwargs["profile_id"])
        form.instance.profile = profile
        return super().form_valid(form)

    def get_success_url(self):
        # Redirect after a successful form submission
        user_id = self.kwargs["user_id"]
        profile_id = self.kwargs["profile_id"]
        return f"/user/{user_id}/profile/{profile_id}/dashboard/symptoms/"
