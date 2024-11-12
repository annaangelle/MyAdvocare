from django.contrib.auth.mixins import UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from user.mixins import AuthenticatedUserMixin

from .models import User  # Ensure you import the User model

#custom mixin
class UserOwnerMixin(UserPassesTestMixin):
    """Restrict access to views if the logged-in user does not own the target user object."""
    def test_func(self):
        user = get_object_or_404(User, pk=self.kwargs['pk'])
        return user == self.request.user

    def handle_no_permission(self):
        return redirect('/user/list/')

# List View - Display all users
class UserListView(AuthenticatedUserMixin, ListView):
    model = User
    template_name = 'user/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        # Optional: Check if the queryset is correct
        print("Fetching user list")  # Check that the correct data is being fetched
        return User.objects.all()

# Detail View - Display a specific user
class UserDetailView(AuthenticatedUserMixin, UserOwnerMixin, DetailView):
    model = User
    template_name = 'user/user_detail.html'
    context_object_name = 'user'

# Create View - Add a new user
class UserCreateView(AuthenticatedUserMixin, CreateView):
    model = User
    template_name = 'user/generic_create_update_template.html'
    fields = ['username', 'email', 'first_name', 'last_name']  # Customize fields as needed
    success_url = reverse_lazy('user_list')
    extra_context = {'action': 'create'}

# Update View - Edit an existing user
class UserUpdateView(AuthenticatedUserMixin, UserOwnerMixin, UpdateView):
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
class UserDeleteView(AuthenticatedUserMixin, UserOwnerMixin, DeleteView):
    model = User
    template_name = 'user/user_confirm_delete.html'
    success_url = reverse_lazy('user_list')


# Create your views here.
from django.views import View
from django.shortcuts import render, redirect
from .models import User  # Adjust import according to your models
from django.contrib.auth import login
from django.shortcuts import redirect

class ProfileMedicationView(View):
    def get(self, request):
        profiles = User.objects.filter(user=request.user)  # Assuming you have a ForeignKey to the user in Profile
        return render(request, 'user/profile_medications.html', {'profiles': profiles})

    def post(self, request):
        selected_profile_id = request.POST.get('profile_id')
        return redirect('medication:medication-list')  # Redirect to medication list after selection

