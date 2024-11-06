from django.urls import reverse_lazy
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


class ListSymptomView(ListView):
    model = Symptom
    template_name = "symptom_list.html"


class DetailSymptomView(DetailView):
    model = Symptom
    template_name = "symptom_detail.html"


class UpdateSymptomView(UpdateView):
    model = Symptom
    fields = ["symptom_type", "symptom_severity", "notes"]
    success_url = reverse_lazy("symptom_tracker:symptom-list")
    template_name = "symptom_form.html"


class DeleteSymptomView(DeleteView):
    model = Symptom
    template_name = "symptom_delete.html"
    success_url = reverse_lazy("symptom_tracker:symptom-list")
# symptom/views.py
from django.views.generic import ListView

class SymptomListView(ListView):
    # Placeholder class for the Symptom List View
    template_name = 'symptom/symptom_list.html'  # Specify the template (if applicable)
    # Optionally, you can define model, context_object_name, etc., later when it's implemented
