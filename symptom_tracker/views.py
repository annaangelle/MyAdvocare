from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .models import Symptom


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
    template_name = "symptom_list.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Retrieve profile_id from the URL kwargs and pass it to the context
        context["profile_id"] = self.kwargs.get("profile_id")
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

from django.views.generic import ListView

class SymptomListView(ListView):
    # Placeholder class for the Symptom List View
    template_name = 'symptom/symptom_list.html'  # Specify the template (if applicable)
    # Optionally, you can define model, context_object_name, etc., later when it's implemented
