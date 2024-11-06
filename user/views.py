from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .models import User  # Ensure you import the User model


# List View - Display all users
class UserListView(ListView):
    model = User
    template_name = 'user/user_list.html'
    context_object_name = 'users'

# Detail View - Display a specific user
class UserDetailView(DetailView):
    model = User
    template_name = 'user/user_detail.html'
    context_object_name = 'user'

# Create View - Add a new user
class UserCreateView(CreateView):
    model = User
    template_name = 'user/generic_create_update_template.html'
    fields = ['username', 'email', 'first_name', 'last_name']  # Customize fields as needed
    success_url = reverse_lazy('user_list')
    extra_context = {'action': 'create'}

# Update View - Edit an existing user
class UserUpdateView(UpdateView):
    model = User
    template_name = 'user/generic_create_update_template.html'
    fields = ['username', 'email', 'first_name', 'last_name']
    success_url = reverse_lazy('user_list')
    extra_context = {'action': 'update'}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'update'  # Ensure 'update' action is set in the context
        return context

# Delete View - Delete a specific user
class UserDeleteView(DeleteView):
    model = User
    template_name = 'user/user_confirm_delete.html'
    success_url = reverse_lazy('user_list')


# Create your views here.
from django.views import View
from django.shortcuts import render, redirect
from .models import Profile  # Adjust import according to your models
from django.contrib.auth import login
from django.shortcuts import redirect

class ProfileMedicationView(View):
    def get(self, request):
        profiles = Profile.objects.filter(user=request.user)  # Assuming you have a ForeignKey to the user in Profile
        return render(request, 'user/profile_medications.html', {'profiles': profiles})

    def post(self, request):
        selected_profile_id = request.POST.get('profile_id')
        return redirect('medication:medication-list')  # Redirect to medication list after selection

def login_view(request):
    # Your existing login logic here...

    if request.method == 'POST':
        # Perform login logic...
        if user is not None:  # Assume user is authenticated successfully
            login(request, user)
            return redirect('select-profile')  # Redirect to the profile selection page
    return render(request, 'users/login.html')  # Adjust according to your login template