from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404, render
from user.models import User
from users.models import Profile
from .models import Symptom
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from .models import Symptom
from django.views.generic import ListView


# Create your views here.
class CreateSymptomView(CreateView):
    model = Symptom
    fields = ["profile", "symptom_type", "symptom_severity", "notes"]
    success_url = reverse_lazy("symptom_tracker:symptom-list")
    template_name = "symptom_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Limit profile choices to those of the logged-in user
        form.fields["profile"].queryset = self.request.user.profiles.all()
        return form
    def get_success_url(self):
        return reverse_lazy("symptom_tracker:symptom-list", kwargs={"profile_id": self.kwargs["profile_id"]})



class ListSymptomView(ListView):
    model = Symptom
    template_name = 'symptom_list.html'
    context_object_name = 'symptoms'

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        profile_id = self.kwargs['profile_id']
        profile = get_object_or_404(Profile, id=profile_id, user_id=user_id)
        return Symptom.objects.filter(profile=profile)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Make sure the profile is available in the context
        profile_id = self.kwargs['profile_id']
        profile = get_object_or_404(Profile, id=profile_id)
        context['profile'] = profile
        return context

class DetailSymptomView(DetailView):
    model = Symptom
    template_name = "symptom_detail.html"


class UpdateSymptomView(UpdateView):
    model = Symptom
    fields = ["symptom_type", "symptom_severity", "notes"]
    success_url = reverse_lazy("symptom_tracker:symptom-list")
    template_name = "symptom_form.html"
    def get_success_url(self):
        # Use self.object to get the updated symptom and its profile_id
        return reverse('symptom_tracker:symptom-list', kwargs={'profile_id': self.object.profile.id})


class DeleteSymptomView(DeleteView):
    model = Symptom
    template_name = "symptom_delete.html"
    def get_success_url(self):
        # Redirect to the symptom list for the specific profile
        return reverse('symptom_tracker:symptom-list', kwargs={'profile_id': self.object.profile.id})# symptom/views.py


class SymptomListView(ListView):
    model = Symptom
    template_name = 'symptom_list.html'

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        profile_id = self.kwargs['profile_id']
        return Symptom.objects.filter(profile__id=profile_id)

