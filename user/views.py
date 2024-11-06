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
