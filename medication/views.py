from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Medication
from users.models import Profile
from users.forms import CustomUserCreationForm
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from .models import Medication
from .forms import MedicationForm  # Import your form
from django.urls import reverse
from django.views.generic.edit import CreateView
from .models import Medication


# Function-based view for listing and adding medications
@login_required(login_url="users:signup")
def medicationlist(request):
    profiles = Profile.objects.filter(user=request.user)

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
            return redirect("users:medication-list")

    # Handle GET request to display existing medications for this profile
    medications = Medication.objects.filter(profile__user=request.user).order_by(
        "-date_taken", "-time_taken"
    )
    return render(request, "medications.html", {"medications": medications, "profiles": profiles})

class MedicationListView(ListView):
    model = Medication
    template_name = 'medication/medication_list.html'

    def get_queryset(self):
        # Ensure profile_id is retrieved from URL kwargs
        profile_id = self.kwargs.get('profile_id')
        if profile_id is None:
            raise ValueError("Profile ID must be provided in the URL.")
        return Medication.objects.filter(profile_id=profile_id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile_id'] = self.kwargs.get('profile_id')  # Pass profile_id to the template context
        return context

class MedicationDetailView(DetailView):
    model = Medication
    template_name = 'medication/medication_detail.html'  # Create this template
    context_object_name = 'medication'

# Update view already created, but ensure it uses the custom template



class MedicationCreateView(CreateView):
    model = Medication
    form_class = MedicationForm
    template_name = 'medication/medication_form.html'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user  # Pass the logged-in user to the form
        return kwargs

    def form_valid(self, form):
        profile = get_object_or_404(Profile, id=self.kwargs['profile_id'])
        form.instance.profile = profile
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = get_object_or_404(Profile, id=self.kwargs['profile_id'])
        return context

    def get_success_url(self):
        return reverse('medication:medication-list', kwargs={'profile_id': self.kwargs['profile_id']})


class MedicationUpdateView(LoginRequiredMixin, UpdateView):
    model = Medication
    form_class = MedicationForm
    template_name = 'medication/medication_form.html'

    def get_queryset(self):
        # Filter to only show medications for profiles of the logged-in user
        return Medication.objects.filter(profile__user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = self.object.profile  # Assuming the Medication model has a profile field
        return context

    def get_success_url(self):
        return reverse('medication:medication-list', kwargs={'profile_id': self.object.profile.id})

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

class MedicationDeleteView(LoginRequiredMixin, DeleteView):
    model = Medication
    def get_success_url(self):
        return reverse('medication:medication-list', kwargs={'profile_id': self.object.profile.id})
    def get_queryset(self):
        return Medication.objects.filter(profile__user=self.request.user)

from django.views.generic import TemplateView

class DashboardView(TemplateView):
    template_name = 'medication/dashboard.html'  # Adjust path if needed

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_id = self.kwargs['profile_id']
        context['profile'] = get_object_or_404(Profile, id=profile_id)
        return context